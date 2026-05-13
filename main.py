import json
import os
from flask import Flask, render_template, request

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, "jobs.json"), encoding="utf-8") as f:
    JOBS = json.load(f)


def search_jobs(keyword: str) -> list:
    kw = keyword.lower()
    return [
        job for job in JOBS
        if kw in job["title"].lower()
        or kw in job["company_name"].lower()
        or kw in job["description"].lower()
    ]


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/search")
def search():
    keyword = request.args.get("q", "").strip()
    results = search_jobs(keyword) if keyword else []
    return render_template("search.html", keyword=keyword, results=results)


if __name__ == "__main__":
    app.run(debug=True)
