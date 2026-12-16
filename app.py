
from flask import Flask, render_template, request, redirect, url_for
from scanner import analyze_url
from email_scanner import analyze_email
from database import (
    create_table,
    save_scan,
    get_history,
    get_statistics,
    clear_history
)

app = Flask(__name__)

# Create database table
create_table()


def get_dashboard_data():
    history = get_history()
    stats = get_statistics()

    chart_data = {
        "labels": ["Low Risk", "Medium Risk", "High Risk"],
        "values": [
            stats["low"],
            stats["medium"],
            stats["high"]
        ]
    }

    return history, stats, chart_data


@app.route("/")
def home():
    history, stats, chart_data = get_dashboard_data()

    return render_template(
        "index.html",
        history=history,
        stats=stats,
        chart_data=chart_data
    )


@app.route("/scan", methods=["POST"])
def scan():
    url = request.form.get("url", "")
    result = analyze_url(url)

    if result.get("risk") not in ["Invalid", "Invalid Input"]:
        save_scan("URL", url, result["risk"], result["score"])

    history, stats, chart_data = get_dashboard_data()

    return render_template(
        "index.html",
        result=result,
        scanned_url=url,
        history=history,
        stats=stats,
        chart_data=chart_data
    )


@app.route("/analyze-email", methods=["POST"])
def analyze_email_route():
    email = request.form.get("email", "")
    email_result = analyze_email(email)

    if email_result.get("risk") not in ["Invalid", "Invalid Input"]:
        save_scan(
            "Email",
            email,
            email_result["risk"],
            email_result["score"]
        )

    history, stats, chart_data = get_dashboard_data()

    return render_template(
        "index.html",
        email_result=email_result,
        analyzed_email=email,
        history=history,
        stats=stats,
        chart_data=chart_data
    )


@app.route("/clear-history", methods=["POST"])
def clear_scan_history():
    clear_history()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
