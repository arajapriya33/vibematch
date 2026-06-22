from flask import Flask, render_template, request
import os
import json
import re
from groq import Groq

app = Flask(__name__)
app.jinja_env.globals['enumerate'] = enumerate

client = Groq(api_key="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")

GENRES = [
    "Action", "Comedy", "Drama", "Thriller", "Sci-Fi",
    "Romance", "Horror", "Mystery", "Fantasy", "Inspirational",
    "Feel-Good", "Dark", "Chill", "Upbeat", "Emotional"
]

def get_recommendations(preferences: str):
    prompt = f"""
You are a media recommendation expert. Based on the user's preferences below, recommend:
- 3 Movies
- 3 Series / TV Shows
- 3 Books
- 3 Music tracks or albums

User preferences: {preferences}

Respond ONLY in this exact JSON format, nothing else, no extra text, no markdown:
{{
  "movies": [
    {{"title": "...", "reason": "one sentence why"}},
    {{"title": "...", "reason": "one sentence why"}},
    {{"title": "...", "reason": "one sentence why"}}
  ],
  "series": [
    {{"title": "...", "reason": "one sentence why"}},
    {{"title": "...", "reason": "one sentence why"}},
    {{"title": "...", "reason": "one sentence why"}}
  ],
  "books": [
    {{"title": "...", "reason": "one sentence why"}},
    {{"title": "...", "reason": "one sentence why"}},
    {{"title": "...", "reason": "one sentence why"}}
  ],
  "music": [
    {{"title": "...", "reason": "one sentence why"}},
    {{"title": "...", "reason": "one sentence why"}},
    {{"title": "...", "reason": "one sentence why"}}
  ]
}}
"""
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.3-70b-versatile",
    )

    raw = chat_completion.choices[0].message.content

    # Strip markdown code fences if present
    raw = raw.strip()
    raw = re.sub(r'^```(?:json)?\s*', '', raw)
    raw = re.sub(r'\s*```$', '', raw)
    raw = raw.strip()

    # Extract JSON object using regex as fallback
    match = re.search(r'\{.*\}', raw, re.DOTALL)
    if match:
        raw = match.group(0)

    return json.loads(raw)


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", genres=GENRES)


@app.route("/recommend", methods=["POST"])
def recommend():
    selected_genres = request.form.getlist("genres")
    custom_input = request.form.get("custom", "").strip()

    all_prefs = selected_genres + ([custom_input] if custom_input else [])

    if len(all_prefs) < 3:
        error = "Please select at least 3 preferences or add custom keywords."
        return render_template("index.html", genres=GENRES, error=error)

    preferences = ", ".join(all_prefs)

    try:
        results = get_recommendations(preferences)
    except Exception as e:
        error = "Something went wrong while fetching recommendations. Please try again."
        return render_template("index.html", genres=GENRES, error=error)

    return render_template("results.html", results=results, selected_genres=selected_genres)


if __name__ == "__main__":
    app.run(debug=True)