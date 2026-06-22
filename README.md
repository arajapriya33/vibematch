# VibeMatch 🎬📚🎵

An AI-powered media recommendation web app that matches your mood and interests to the perfect movies, series, books, and music.

---

## What it does

You pick 3+ genres or moods (like *Thriller*, *Chill*, *Emotional*), optionally describe your taste in your own words, and VibeMatch uses the Groq AI API to return 12 personalized picks across 4 categories.

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python + Flask |
| AI | Groq API (`llama-3.3-70b-versatile`) |
| Frontend | HTML + CSS (dark theme) |
| Templating | Jinja2 |

---

## Folder Structure

```
D:\vibematch\
├── venv\                  # Virtual environment
├── app.py                 # Flask backend + Groq API logic
├── requirements.txt       # Python dependencies
└── templates\
    ├── index.html         # Homepage with genre/mood selector
    └── results.html       # Results page with 12 recommendations
```

---

## Setup & Installation

### 1. Clone or download the project

```powershell
cd D:\
# Place the vibematch folder here
```

### 2. Create a virtual environment

```powershell
cd D:\vibematch
python -m venv venv
```

### 3. Activate the virtual environment

```powershell
venv\Scripts\activate
```

### 4. Install dependencies

```powershell
pip install -r requirements.txt
```

---

## Running the App

Every time you want to run it:

```powershell
cd D:\vibematch
venv\Scripts\activate
python app.py
```

Then open your browser and go to:

```
http://127.0.0.1:5000
```

---

## How it Works

1. User visits the homepage and selects **3 or more** genres/moods
2. Optionally adds a custom description (e.g. *"slow burn stories, mind-bending plots"*)
3. Flask sends the preferences to the **Groq API** as a structured prompt
4. Groq returns a **JSON response** with 3 picks each for movies, series, books, and music
5. The results page displays all **12 recommendations** with reasons

---

## API Configuration

The Groq API key is hardcoded in `app.py`:

```python
client = Groq(api_key="your-groq-api-key")
```

To get your own free API key, sign up at [console.groq.com](https://console.groq.com).

---

## Dependencies

```
flask
groq
```

Install with:

```powershell
pip install -r requirements.txt
```

---

## Available Genres / Moods

Action, Comedy, Drama, Thriller, Sci-Fi, Romance, Horror, Mystery, Fantasy, Inspirational, Feel-Good, Dark, Chill, Upbeat, Emotional

---

## Known Behaviour

- Groq occasionally wraps responses in markdown — the app handles this automatically using regex-based JSON extraction
- If the API fails for any reason, a friendly error is shown on the homepage instead of crashing

---


## Author

**Rajapriya** — App Development Intern @ Decodelabs  
Built as part of hands-on internship project work.

---

## License

This project is for educational and portfolio purposes.