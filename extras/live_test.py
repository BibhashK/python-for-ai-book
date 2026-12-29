"""Runs the AI notebooks and apps for real, with your own key or keys.

    python extras/live_test.py

It makes about 25 small AI calls for each key in your .env, and waits when your service says "slow down".
The result is saved in live_test_report.txt. Your key is never written there.
"""
import builtins
import contextlib
import io
import json
import os
import re
import sys
import tempfile
import time
import traceback
from importlib.util import find_spec
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "apps"))
import brain

with contextlib.suppress(Exception):
    sys.stdout.reconfigure(encoding="utf-8")
report = []
failed = 0
blocked = False  # True when the service keeps refusing more calls


# A word that a correct answer must contain, for topics with a clear answer.
EXPECTED = {"46": "Asha", "47": "Ramen 24.0", "48": "correct",
            "51": "8", "53": "Pune"}


def secrets():
    return [s for s in (brain._setting(n) for n in brain.KEY_NAMES.values()) if s]


def say(text):
    for secret in secrets():
        text = text.replace(secret, "[your key]")
    text = re.sub(r"org_\w+", "[your organisation]", text)
    report.append(text)
    (ROOT / "live_test_report.txt").write_text(
        "\n".join(report) + "\n", encoding="utf-8")
    print(text, flush=True)


def step(name, work):
    """Run one check. Wait and try again if there were too many requests."""
    global failed, blocked
    if blocked:
        say(f"SKIP  {name}: the limit of this service was reached")
        return False
    for attempt in range(3):
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                result = work()
            text = out.getvalue().strip() or str(result or "")
            wanted = EXPECTED.get(name[:2], "")
            if wanted not in text:
                raise AssertionError(f"Expected '{wanted}' in the answer: {text}")
            say(f"OK    {name}")
            for line in text.splitlines()[:12]:
                say("        " + line[:160])
            return True
        except Exception as error:
            busy = any(code in str(error) for code in ("429", "503"))
            if "per day" in str(error):
                attempt = 2  # waiting a minute will not help
            if busy and attempt < 2:
                response = getattr(error, "response", None)
                headers = getattr(response, "headers", None) or {}
                asked = headers.get("retry-after", "not given")
                say(f"WAIT  {name}: 65 seconds (service asks for: {asked}). "
                    + " ".join(str(error).split())[:700])
                time.sleep(65)
                continue
            blocked = busy
            failed += 1
            say(f"FAIL  {name}")
            for line in traceback.format_exc().splitlines()[-6:]:
                say("        " + line[:400])
            return False


def notebook(name, answers=()):
    cells = json.loads((ROOT / "notebooks" / name).read_text(encoding="utf-8"))["cells"]
    space = {"__name__": "notebook"}
    replies = iter(answers)
    os.chdir(ROOT / "notebooks")
    title = name
    old_input = builtins.input
    builtins.input = lambda prompt="": next(replies)
    try:
        for cell in cells:
            source = "".join(cell["source"])
            if cell["cell_type"] == "markdown":
                if source.startswith("## "):
                    title = source.splitlines()[0][3:]
                continue
            if source.startswith("# Write your version"):
                continue
            lines = [l[:len(l) - len(l.lstrip())] + "pass"
                     if l.lstrip().startswith("%") else l
                     for l in source.splitlines()]
            if (brain.provider() == "groq" and title[:2] in ("50", "51")
                    and find_spec("sentence_transformers") is None):
                say(f"SKIP  {title}: needs pip install sentence-transformers")
                continue
            code = compile("\n".join(lines), title, "exec")
            step(title, lambda: exec(code, space))
    finally:
        builtins.input = old_input


def streamlit_app(file, text):
    from streamlit.testing.v1 import AppTest
    app = AppTest.from_file(str(ROOT / "apps" / file), default_timeout=120).run()
    app.text_area[0].set_value(text).run()
    app.button[0].click().run()
    problems = [e.value for e in app.exception] + [e.value for e in app.error]
    if problems:
        raise RuntimeError("; ".join(map(str, problems)))
    if app.metric:
        for row in app.dataframe[0].value.values.tolist():
            print(row)
        total = app.metric[0].value
        assert total == "91.50", f"The total should be 91.50, not {total}"
        return f"Total {total}"
    return app.markdown[0].value


def api():
    from fastapi.testclient import TestClient
    import server
    reply = TestClient(server.app).post(
        "/summary", json={"text": "The pool opens at 8. Bring a towel."})
    reply.raise_for_status()
    return reply.json()


def main():
    global blocked
    say(f"Python {sys.version.split()[0]} on {sys.platform}")
    chosen = brain._setting("AI_PROVIDER").lower()
    services = [name for name, key in brain.KEY_NAMES.items()
                if brain._setting(key) and chosen in ("", name)]
    if not services:
        try:
            brain.provider()
        except RuntimeError as error:
            say(f"FAIL  {error}")
        sys.exit(1)

    for service in services:
        os.environ["AI_PROVIDER"] = service
        blocked = False
        say(f"\n=== {service}, model: {brain.model()} ===")
        if not step("First call",
                    lambda: brain.ask("Reply with the single word: ready")):
            continue
        notebook("part6_language_models.ipynb", ["What is a list?", "stop"])
        notebook("part7_ai_that_does_things.ipynb")
        os.chdir(tempfile.mkdtemp())  # keeps test data out of your own database
        step("App: text simplifier",
             lambda: streamlit_app("simplifier_app.py",
                                   "The aforementioned remuneration is forthcoming."))
        step("App: expense assistant",
             lambda: streamlit_app("expense_app.py",
                                   "ramen 9.50, night train 42, museum 12, hostel 28"))
        step("App: summary API", api)

    say(f"\nFINISHED with {failed} problem(s)")
    sys.exit(bool(failed))


if __name__ == "__main__":
    main()
