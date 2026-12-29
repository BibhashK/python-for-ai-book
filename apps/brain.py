"""The AI helper used by every notebook and app in this repository.

Bring your own key: Google Gemini or Groq. You need only one of them.
The rest of the code calls ask(), extract() and embed(), and never needs
to know which service answers.
"""
import os
from typing import Literal

import numpy as np
from pydantic import BaseModel

GEMINI_MODEL = "gemini-3.5-flash-lite"  # free limit: hundreds of calls a day
GROQ_MODEL = "openai/gpt-oss-120b"
TIMEOUT = 60  # seconds. Without it, a lost reply would freeze your program.
KEY_NAMES = {"gemini": "GEMINI_API_KEY", "groq": "GROQ_API_KEY"}
KEY_PAGES = {"gemini": "https://aistudio.google.com/apikey",
             "groq": "https://console.groq.com/keys"}

_clients = {}
_embedder = None


# ---------- 1. Find the key ----------

def _setting(name):
    """Look in Colab Secrets first, then in .env and the environment."""
    try:
        from google.colab import userdata
    except ImportError:
        userdata = None
    if userdata is not None:
        try:
            value = userdata.get(name)
            if value and value.strip():
                return value.strip()
        except Exception:
            pass  # The secret is missing, or notebook access is off.
    else:
        from dotenv import load_dotenv
        load_dotenv()
    return os.environ.get(name, "").strip()


def provider():
    """Return "gemini" or "groq", depending on the key that was found."""
    choice = _setting("AI_PROVIDER").lower()
    if choice and choice not in KEY_NAMES:
        raise RuntimeError("AI_PROVIDER must be gemini or groq.")
    for name in ([choice] if choice else KEY_NAMES):
        if _setting(KEY_NAMES[name]):
            return name
    wanted = [choice] if choice else list(KEY_NAMES)
    lines = [f"  {KEY_NAMES[n]}  ->  {KEY_PAGES[n]}" for n in wanted]
    raise RuntimeError(
        "No AI key found. Create one, then save it under this name:\n"
        + "\n".join(lines)
        + "\nIn Colab: key icon on the left, and switch on notebook access."
        + "\nOn your computer: put it in the .env file.")


def model():
    default = GEMINI_MODEL if provider() == "gemini" else GROQ_MODEL
    return _setting("AI_MODEL") or default


def _client():
    name = provider()
    key = _setting(KEY_NAMES[name])
    if (name, key) not in _clients:
        if name == "gemini":
            from google import genai
            # attempts=1: show a "too many requests" error at once. Otherwise
            # the library waits silently, sometimes for many minutes.
            _clients[name, key] = genai.Client(
                api_key=key,
                http_options={"timeout": TIMEOUT * 1000,
                              "retry_options": {"attempts": 1}})
        else:
            from groq import Groq
            _clients[name, key] = Groq(
                api_key=key, timeout=TIMEOUT, max_retries=0)
    return _clients[name, key]


# ---------- 2. Ask a question (topic 44) ----------

def ask(question, role="Be brief and clear."):
    """Send text, get text back."""
    if provider() == "gemini":
        reply = _client().interactions.create(
            model=model(), input=question,
            system_instruction=role, store=False)
        return reply.output_text
    reply = _client().chat.completions.create(
        model=model(),
        messages=[{"role": "system", "content": role},
                  {"role": "user", "content": question}])
    return reply.choices[0].message.content


# ---------- 3. Fill in a form (topic 47) ----------

def _strict(node):
    """Groq's strict mode wants every field required and no extra fields."""
    if isinstance(node, list):
        return [_strict(item) for item in node]
    if not isinstance(node, dict):
        return node
    fields = node.get("properties", {})
    node = {key: _strict(value) for key, value in node.items()
            if key not in ("default", "properties")}
    if node.get("type") == "object":
        node["properties"] = {n: _strict(f) for n, f in fields.items()}
        node["required"] = list(fields)
        node["additionalProperties"] = False
    return node


def extract(form, text):
    """Let the model fill in a Pydantic form, then check the types."""
    schema = form.model_json_schema()
    if provider() == "gemini":
        reply = _client().interactions.create(
            model=model(), input=text, store=False,
            response_format={"type": "text",
                             "mime_type": "application/json",
                             "schema": schema})
        return form.model_validate_json(reply.output_text)
    reply = _client().chat.completions.create(
        model=model(),
        messages=[{"role": "user", "content": text}],
        response_format={"type": "json_schema",
                         "json_schema": {"name": form.__name__,
                                         "strict": True,
                                         "schema": _strict(schema)}})
    return form.model_validate_json(reply.choices[0].message.content)


# ---------- 4. Turn text into numbers (topic 50) ----------

def embed(text):
    """Gemini has an embedding model. With Groq, a small free model runs
    on your own machine instead (sentence-transformers)."""
    global _embedder
    if provider() == "gemini":
        reply = _client().models.embed_content(
            model="gemini-embedding-2", contents=text)
        return np.array(reply.embeddings[0].values)
    for label in ("task: search result | query: ", "title: none | text: "):
        text = text.removeprefix(label)  # only Gemini uses these labels
    if _embedder is None:
        try:
            from sentence_transformers import SentenceTransformer
        except ImportError:
            raise RuntimeError("Embeddings with a Groq key need one more "
                               "package: pip install sentence-transformers")
        _embedder = SentenceTransformer("all-MiniLM-L6-v2")
    return np.array(_embedder.encode(text))


# ---------- 5. Final project: read an expense note ----------

class Expense(BaseModel):
    item: str
    amount: float
    category: Literal["Food", "Travel", "Stay", "Other"]


class Note(BaseModel):
    expenses: list[Expense]


def read_note(text):
    rule = "List every expense. Invent nothing.\n"
    return extract(Note, rule + text).expenses
