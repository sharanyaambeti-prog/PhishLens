# PhishLens – Phishing Detection & Awareness Platform

PhishLens is a beginner-friendly cybersecurity awareness platform designed to help users identify common phishing indicators in URLs and email messages.

It analyzes submitted content using rule-based detection techniques and provides a risk score with explanations of the indicators found.

## Features

- **URL Scanner:** Checks URLs for suspicious characteristics such as insecure HTTP connections, URL shorteners, IP-based hosts and suspicious keywords.
- **Email Analyzer:** Examines email content for urgency, sensitive information requests, suspicious phrases and links.
- **Risk Assessment:** Assigns a risk category and score from 0 to 100.
- **Explainable Results:** Displays the indicators that contributed to the assessment.
- **Scan History:** Stores previous scan results locally using SQLite.
- **Dashboard:** Displays scan statistics and a risk distribution chart.
- **History Filters:** Search and filter records by scan type and risk level.
- **Clear History:** Allows users to delete stored scan records.
- **Phishing Awareness Lab:** Provides educational content about common phishing techniques.
- **Awareness Quiz:** Tests users' understanding of phishing awareness.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend logic |
| Flask | Web application framework |
| HTML | Page structure |
| CSS | Styling and responsive layout |
| JavaScript | Interactive features |
| SQLite | Local scan history database |
| Chart.js | Dashboard chart |

## Project Structure

```text
PhishLens/
│
├── static/
│   ├── script.js
│   └── style.css
│
├── templates/
│   └── index.html
│
├── app.py
├── scanner.py
├── email_scanner.py
├── database.py
├── test_scanner.py
├── test_email.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd PhishLens
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in your browser

Visit:

```text
http://127.0.0.1:5000
```

## Running Tests

Run the URL scanner tests:

```bash
python -m unittest test_scanner.py -v
```

Run the email analyzer tests:

```bash
python -m unittest test_email.py -v
```

## How It Works

1. The user submits a URL or email message.
2. The application analyzes the submitted content using predefined detection rules.
3. Suspicious indicators contribute to a risk score.
4. PhishLens displays the risk category and detected indicators.
5. Valid scan results are stored in the local SQLite database.
6. Dashboard statistics and scan history are updated.

## Limitations

- PhishLens uses rule-based detection rather than machine learning or commercial threat intelligence.
- A high-risk result does not prove that content is malicious.
- A low-risk result does not guarantee that content is safe.
- The application does not perform live website reputation checks.
- Detection depends on the indicators covered by its existing rules.

Always verify suspicious messages through official channels. Never share passwords or OTPs with untrusted sources.

## Future Scope

- Integration with trusted threat intelligence services.
- Improved URL and email detection techniques.
- Additional automated test coverage.
- Enhanced security and privacy controls.
- Deployment as a publicly accessible web application.

## Project Purpose

PhishLens was developed as a cybersecurity learning and portfolio project to explore phishing awareness, rule-based detection, web development and basic database integration.

---

**PhishLens – Stay Alert. Stay Secure.**