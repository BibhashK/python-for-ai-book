![Python for AI: the code from the book](images/banner.png)

# Python for AI: the code

All the code from **Python for AI: The Zero-Fluff Visual Playbook** by [Wandermindset](https://wandermindset.com). 68 topics and 5 projects, made for people who have never programmed.

**Get the book:** [Python for AI on Gumroad](https://bibhash2.gumroad.com/l/python-for-ai), a 185-page PDF that explains every example here, one topic at a time. 14-day refund.

**New here?** Open [Part 1 in Colab](https://colab.research.google.com/github/BibhashK/python-for-ai-book/blob/main/notebooks/part1_first_steps.ipynb) and press play on the first cell. Nothing to install, and no key needed until topic 43. Part 9 needs no key either.

[Start in your browser](#start-in-your-browser) | [Bring your own key](#bring-your-own-key) | [Run it on your computer](#run-it-on-your-computer) | [Something went wrong](#something-went-wrong)

## Start in your browser

You need a free Google account. Click a Colab button, then run the cells from top to bottom.

| Part | Notebook | Topics | You learn | Key needed | Open |
|---|---|---|---|---|---|
| 1 | [First steps](notebooks/part1_first_steps.ipynb) | 1 to 7 | `print`, variables, strings, input | no | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/BibhashK/python-for-ai-book/blob/main/notebooks/part1_first_steps.ipynb) |
| 2 | [Decisions and collections](notebooks/part2_decisions_and_collections.ipynb) | 8 to 17 | `if`, lists, loops, dictionaries. Project: budget tracker | no | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/BibhashK/python-for-ai-book/blob/main/notebooks/part2_decisions_and_collections.ipynb) |
| 3 | [Reusable code](notebooks/part3_reusable_code.ipynb) | 18 to 26 | Functions, errors, files, JSON, classes | no | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/BibhashK/python-for-ai-book/blob/main/notebooks/part3_reusable_code.ipynb) |
| 4 | [Working with data](notebooks/part4_working_with_data.ipynb) | 27 to 32 | NumPy, pandas, charts. Project: sales report | no | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/BibhashK/python-for-ai-book/blob/main/notebooks/part4_working_with_data.ipynb) |
| 5 | [Machine learning](notebooks/part5_machine_learning.ipynb) | 33 to 40 | Train, test and measure your first models | no | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/BibhashK/python-for-ai-book/blob/main/notebooks/part5_machine_learning.ipynb) |
| 6 | [Language models](notebooks/part6_language_models.ipynb) | 41 to 48 | AI calls, prompts, memory, checking answers. Project: study coach | yes | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/BibhashK/python-for-ai-book/blob/main/notebooks/part6_language_models.ipynb) |
| 7 | [AI that does things](notebooks/part7_ai_that_does_things.ipynb) | 49 to 53 | Web APIs, embeddings, RAG, tools, agents | yes | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/BibhashK/python-for-ai-book/blob/main/notebooks/part7_ai_that_does_things.ipynb) |
| 8 | [Build and ship](apps) | 54 to 60 | Your own apps. Project: expense assistant | yes | [On your computer](#run-it-on-your-computer) |
| 9 | [Dunder methods](notebooks/part9_dunder_methods.ipynb) | 61 to 68 | The methods inside AI libraries: `__call__`, `__len__`, `__or__` and more. Project: tiny AI toolkit | no | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/BibhashK/python-for-ai-book/blob/main/notebooks/part9_dunder_methods.ipynb) |

**Part 9** explains the double-underscore methods you meet in PyTorch, LangChain and the OpenAI and Gemini libraries. You can read it right after part 3.

Colab may warn that the notebook comes from GitHub. That is normal. To keep your changes, choose **File > Save a copy in Drive**.

## Bring your own key

An API key is a secret password that lets your code use an AI service. This repository does not include one. You use your own, from **Google Gemini or Groq**. One is enough.

![One helper, brain.py, works with a Gemini key or a Groq key](images/how_it_works.png)

| | Google Gemini | Groq |
|---|---|---|
| Used in the book | Yes, same code | Works through `brain.py`, answers differ a little |
| Get a key | [aistudio.google.com/apikey](https://aistudio.google.com/apikey) | [console.groq.com/keys](https://console.groq.com/keys) |
| Name of the secret | `GEMINI_API_KEY` | `GROQ_API_KEY` |
| Topics 50 and 51 (embeddings) | Works directly | Downloads one extra free model |
| Model used | `gemini-3.5-flash-lite` | `openai/gpt-oss-120b` |
| Limits and prices | [Gemini](https://ai.google.dev/gemini-api/docs/pricing) | [Groq](https://console.groq.com/docs/rate-limits) |

**Not sure?** Take Gemini. The pages in the book then match your code exactly.

Both services have a free tier with a limit per minute and per day. We chose these models because their free limits are enough for the whole book. The stronger `gemini-3.8-flash` allowed only 20 free requests a day in December 2026. To try another model, save its name as `AI_MODEL`. Limits and prices change, so check the pages above.

### Get a Gemini key

![Four steps to get a Gemini key](images/key_gemini.png)

### Get a Groq key

![Four steps to get a Groq key](images/key_groq.png)

### Save the key in Colab

1. Click the **key icon** in the left bar.
2. Choose **Add new secret**.
3. Name: `GEMINI_API_KEY` or `GROQ_API_KEY`. Value: your key.
4. Switch on **Notebook access**.
5. Run the setup cell. It prints which service it uses.

### Keep it safe

- Never type a key into a code cell, a screenshot or a chat.
- Never upload your `.env` file. The `.gitignore` file here already blocks it.
- Leaked a key? Delete it on the page where you made it, then create a new one.
- Do not send private data. Free plans may use what you send. Read the terms of your service.

## Run it on your computer

You need [Python 3.12 or newer](https://www.python.org/downloads/) and [VS Code](https://code.visualstudio.com/).

**1. Download.** On this page, choose **Code > Download ZIP** and unpack it. Open the folder in VS Code.

**2. Install the packages.** Some examples use packages that do not come with Python, such as pandas. The file [`requirements.txt`](requirements.txt) is the shopping list, and `pip` is the tool that fetches everything on it.

**The quick way on Windows:** double-click `setup.bat` in the folder, wait for `DONE`, and go to step 3.

**By hand:** in VS Code, choose **Terminal > New Terminal**. Type these lines one at a time and press Enter after each:

Windows:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
copy .env.example .env
```

Mac or Linux:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
cp .env.example .env
```

What the three lines do:

1. Make a private folder, `.venv`, so these packages do not mix with your other projects.
2. Read `requirements.txt` and install every package on the list. This takes a few minutes. It worked if you see `Successfully installed`.
3. Make your own `.env` file for your key.

You do this once. If the install fails, look at [Something went wrong](#something-went-wrong).

**Only want one part?** Parts 1 to 3 and part 9 need no packages at all, only Python.

**3. Add your key.** Open `.env`, paste your key after the right name, and save:

```
GEMINI_API_KEY=paste-your-key-here
```

**4. Check.** Open a new terminal. VS Code normally switches on `.venv` for you, and you see `(.venv)` at the start of the line. If not, press **Ctrl/Cmd + Shift + P**, choose **Python: Select Interpreter**, pick `.venv`, and open another terminal. Then:

```
python check_setup.py
```

You should see `All set.` To test every AI example with your key, double-click `test.bat` or run `python extras/live_test.py`. It makes about 25 small calls for each key and saves the result in `live_test_report.txt`.

**5. Run something.**

| Topic | Type this in the terminal |
|---|---|
| 55 Text simplifier | `streamlit run apps/simplifier_app.py` |
| 56 Database | `python apps/database.py` |
| 57 Your own API | `fastapi dev apps/server.py`, then open http://127.0.0.1:8000/docs |
| 59 A test that finds a bug | `pytest apps/tip_with_bug.py` (it should fail) |
| 60 Daily limit | `python apps/budget.py` |
| Project: expense assistant | `streamlit run apps/expense_app.py` |

Press **Ctrl + C** in the terminal to stop an app.

The final project turns messy notes into a table, a total and a chart:

<img src="images/expense_app.png" alt="The expense assistant with four sample expenses and a total of 91.50" width="560">

## Something went wrong

| You see | Do this |
|---|---|
| `No AI key found` | Check the name of the secret, letter by letter. In Colab, switch on **Notebook access**. |
| `NameError` | Run the cells above it first, from the top. |
| `ModuleNotFoundError` | In Colab, run the setup cell. On your computer, repeat step 2. |
| `Could not open requirements file` | The terminal is in the wrong folder. In VS Code, choose **File > Open Folder** and pick the folder that holds `requirements.txt`. Then open a new terminal. |
| `py` or `python3` is not recognised | Python is not installed, or the terminal was open during the install. Install it from [python.org](https://www.python.org/downloads/), then open a new terminal. |
| 401 or 403 | The key is wrong, deleted or not allowed. Create a new one. |
| 404, or "model not found" | The model name has changed. Pick a current one from your service's list and save it as `AI_MODEL`, next to your key. |
| `timed out` | The service did not answer within 60 seconds. Try again, then check your internet connection or VPN. |
| 503 | The service is busy. Try again in a few minutes. |
| 429 | Too many requests, per minute or per day. Wait a minute, then check your limits. |
| The wrong service answers | You saved both keys. Add `AI_PROVIDER` with the value `gemini` or `groq`. |

Still stuck? Open an issue and paste the last line of the error. Remove your key first.

## What is in here

```
notebooks/          parts 1 to 7 and part 9, ready for Colab
apps/               part 8 and the final project
apps/brain.py       the AI helper: ask(), extract(), embed()
setup.bat           one-click setup for Windows (it runs install.py)
test.bat            tests every AI example with your key
extras/             test with your own key, count dunder methods
tests/              run with: pytest   (no key needed)
requirements.txt    the packages to install, with a note on each
check_setup.py      checks Python, packages and key
.env.example        copy to .env and add your key
```

## The book

![A spread from the book: learn on the left, review on the right](images/inside_the_book.png)

Each topic is two pages. Learn on the left, test yourself on the right.

The book is not part of this repository. Find it at [wandermindset.com](https://wandermindset.com).

## Licence

The code is under the [MIT License](LICENSE): use it, change it, build on it. The licence does not cover the book, or the cover and pages shown in the `images` folder. Those are © 2026 Wandermindset, all rights reserved.

Google, Gemini, Colab, Groq and other names belong to their owners. This is an independent project.
