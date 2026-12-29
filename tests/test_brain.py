"""These tests need no key and no internet. Stand-ins replace both services."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace as Box

import pytest

sys.path.insert(0, str(Path(__file__).parents[1] / "apps"))
import brain

NOTE = {"expenses": [{"item": "ramen", "amount": 9.5, "category": "Food"}]}


class FakeGemini:
    def __init__(self):
        self.calls = []
        self.interactions = self
        self.models = self

    def create(self, **call):
        self.calls.append(call)
        text = json.dumps(NOTE) if "response_format" in call else "hello"
        return Box(output_text=text)

    def embed_content(self, **call):
        return Box(embeddings=[Box(values=[1.0, 0.0])])


class FakeGroq:
    def __init__(self):
        self.calls = []
        self.chat = Box(completions=self)

    def create(self, **call):
        self.calls.append(call)
        text = json.dumps(NOTE) if "response_format" in call else "hello"
        return Box(choices=[Box(message=Box(content=text))])


@pytest.fixture(autouse=True)
def clean(monkeypatch):
    """Ignore the reader's real keys during tests."""
    values = {}
    monkeypatch.setattr(brain, "_setting", lambda name: values.get(name, ""))
    return values


@pytest.fixture(params=["gemini", "groq"])
def service(request, clean, monkeypatch):
    clean[brain.KEY_NAMES[request.param]] = "test"
    fake = FakeGemini() if request.param == "gemini" else FakeGroq()
    monkeypatch.setattr(brain, "_client", lambda: fake)
    return fake


def test_ask(service):
    assert brain.ask("Hi") == "hello"


def test_extract(service):
    expense = brain.read_note("ramen 9.50")[0]
    assert (expense.item, expense.amount) == ("ramen", 9.5)


def test_gemini_embed(clean, monkeypatch):
    clean["GEMINI_API_KEY"] = "test"
    monkeypatch.setattr(brain, "_client", FakeGemini)
    assert brain.embed("pool").tolist() == [1.0, 0.0]


def test_groq_embed_drops_gemini_labels(clean, monkeypatch):
    clean["GROQ_API_KEY"] = "test"
    seen = []
    monkeypatch.setattr(brain, "_embedder",
                        Box(encode=lambda text: seen.append(text) or [1.0]))
    brain.embed("title: none | text: pool")
    assert seen == ["pool"]


def test_no_key_explains_what_to_do():
    with pytest.raises(RuntimeError, match="console.groq.com/keys"):
        brain.provider()


def test_choice_wins_when_both_keys_exist(clean):
    clean.update(GEMINI_API_KEY="a", GROQ_API_KEY="b")
    assert brain.provider() == "gemini"
    clean["AI_PROVIDER"] = "groq"
    assert brain.provider() == "groq"


def test_groq_schema_is_strict():
    class Form(brain.BaseModel):
        name: str
        note: str | None = None
        rows: list[brain.Expense] = []

    def check(node):
        if isinstance(node, list):
            [check(n) for n in node]
        elif isinstance(node, dict):
            if node.get("type") == "object":
                assert node["required"] == list(node["properties"])
                assert node["additionalProperties"] is False
            assert "default" not in node
            [check(n) for n in node.values()]

    check(brain._strict(Form.model_json_schema()))
