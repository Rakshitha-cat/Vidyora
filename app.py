from flask import Flask, render_template, request, jsonify
from google import genai
from dotenv import load_dotenv
import sqlite3
import os
import time
from datetime import datetime

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Gemini configuration
api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key) if api_key else None

MODEL = "gemini-3.5-flash-lite"


# Database
def get_db():

    conn = sqlite3.connect("learning.db")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS activities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            activity TEXT,
            created_at TEXT
        )
    """)

    return conn


# Save activities
def save_activity(activity):

    conn = get_db()

    conn.execute(
        "INSERT INTO activities(activity, created_at) VALUES (?, ?)",
        (activity, datetime.now().strftime("%Y-%m-%d %H:%M"))
    )

    conn.commit()
    conn.close()


# Homepage
@app.route("/")
def home():

    return render_template("index.html")


# AI prompts
@app.route("/api/ai", methods=["POST"])
def ai_assistant():

    data = request.get_json(silent=True) or {}

    task = data.get("task")
    text = data.get("text", "").strip()
    language = data.get("language", "English")

    if not text:
        return jsonify({"error": "Please enter some text."}), 400

    if len(text) > 5000:
        return jsonify({"error": "Please enter less than 5000 characters."}), 400

    if client is None:
        return jsonify({
            "error": "API key missing. Check your .env file."
        }), 500

    prompts = {

        "translate": f"""
        Translate the following text into {language}.

        Maintain the original meaning.
        Use natural and grammatically correct language.

        Text: {text}
        """,

        "lesson": f"""
        You are an expert educational teacher.

        Explain {text} in {language}.

        Include:
        1. Introduction
        2. Simple explanation
        3. Important points
        4. Real-life examples
        5. Summary

        Use student-friendly language.
        """,

        "ask": f"""
        You are a friendly AI educational tutor.

        Answer this student question in {language}.

        Explain step by step using simple examples.

        Question: {text}
        """,

        "quiz": f"""
        Generate 5 multiple-choice questions about {text}.

        Language: {language}

        Include:
        - Four options per question.
        - Correct answer.
        - Short explanation.

        Keep the questions educational and clear.
        """
    }

    if task not in prompts:
        return jsonify({"error": "Invalid task."}), 400

    try:

        # Retry temporary server overloads
        for attempt in range(3):

            try:

                response = client.models.generate_content(
                    model=MODEL,
                    contents=prompts[task]
                )

                result = response.text

                if not result:
                    raise ValueError("The AI returned an empty response.")

                save_activity(task)

                return jsonify({"result": result})

            except Exception as error:

                error_text = str(error)

                if (
                    ("503" in error_text or "UNAVAILABLE" in error_text)
                    and attempt < 2
                ):
                    time.sleep(2 ** attempt)
                    continue

                raise error

    except Exception as error:

        print("AI ERROR:", error)

        if "503" in str(error) or "UNAVAILABLE" in str(error):

            message = "AI service is temporarily busy. Please try again."

        elif "429" in str(error):

            message = "API usage limit reached. Please try later."

        else:

            message = "Unable to generate a response. Check your API settings."

        return jsonify({"error": message}), 500


# Analytics
@app.route("/api/analytics")
def analytics():

    conn = get_db()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT activity, COUNT(*)
        FROM activities
        GROUP BY activity
    """)

    rows = cursor.fetchall()

    conn.close()

    data = {
        "translate": 0,
        "lesson": 0,
        "ask": 0,
        "quiz": 0
    }

    for activity, count in rows:

        data[activity] = count

    return jsonify(data)


if __name__ == "__main__":

    get_db().close()

    app.run(debug=True)