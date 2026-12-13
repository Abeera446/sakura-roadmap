# 🌸 Sakura Roadmap

*Plant a skill today and watch it bloom, week by week.*

I built this web app as part of the **Generative & Agentic AI Training** course offered by **PakAngels, HEC-NCEAC and PEC**.

🌸 **[Try the live app here](https://sakura-roadmap.streamlit.app)** 🌸

## Purpose

Starting a new skill can feel overwhelming: what should you learn first, and how much can you cover in the time you have? Sakura Roadmap turns your goal into a step-by-step, week-by-week plan.

## What it does

You tell the app:

1. The skill you want to learn
2. Your current level
3. When you want to finish
4. How many hours you can study per week

It then creates a personalised roadmap with a goal, topics in order, a weekly plan with practice tasks, a final project, free resources and study tips. You can download the roadmap as a Markdown file.

> The roadmap is AI-generated, so please double-check the suggested resources and adjust the pace to suit you.

## What it's made of

| Tool | Role |
| --- | --- |
| Python | Programming language |
| Streamlit | Web interface and deployment |
| Groq API | Runs the AI model |
| `openai/gpt-oss-120b` | The model that writes the roadmap |
| Custom CSS | Cherry blossom theme with falling petals |

| File | Contents |
| --- | --- |
| `app.py` | The app's code |
| `requirements.txt` | Python libraries the app needs |
| `.streamlit/config.toml` | Theme colours |

## How to Run

1. Install [Python](https://www.python.org/downloads/) (3.10 or newer). On Windows, tick **Add Python to PATH** if the installer offers it.
2. On this GitHub page, click the green **Code** button, then **Download ZIP**. Unzip it.
3. Open a terminal in the unzipped folder. On Windows, open the folder, type `cmd` in the address bar and press Enter. On a Mac, open Terminal, type `cd ` (with a space), drag the folder into the window and press Enter.
4. Install what the app needs:

```bash
python -m pip install -r requirements.txt
```

5. Start the app:

```bash
python -m streamlit run app.py
```

On a Mac, type `python3` instead of `python`.

6. The app opens in your browser. Paste your own free [Groq API key](https://console.groq.com/keys) into the box and grow your roadmap! 🌷
