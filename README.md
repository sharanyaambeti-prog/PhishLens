# PhishLens – Phishing Detection & Awareness Platform

PhishLens is a web-based cybersecurity application designed to identify potential phishing URLs and suspicious email content using rule-based analysis. It also provides an interactive phishing awareness section to help users understand common online threats.

## Live Demo

**Live Website:** https://phishlens-t3yk.onrender.com/

**GitHub Repository:** https://github.com/sharanyaambeti-prog/PhishLens

## Project Overview

Phishing attacks use deceptive websites and emails to trick users into revealing sensitive information. PhishLens helps users recognize common phishing indicators by analyzing URLs and email content and presenting understandable risk assessments.

The application is built using Python and Flask, with a responsive web interface and an SQLite database for storing scan history.

## Features

- **URL Scanner:** Analyzes URLs for suspicious patterns, IP-based hosts, URL shorteners, HTTP usage and suspicious keywords.
- **Email Analyzer:** Checks email content for urgency-related language, sensitive information references, suspicious phrases and links.
- **Risk Assessment:** Generates a risk score from 0 to 100 and classifies results as Low, Medium or High Risk.
- **Dashboard:** Displays scan statistics, risk distribution and recent scan activity.
- **Scan History:** Stores previous scan results and provides filtering options.
- **Phishing Awareness Lab:** Provides educational content about phishing techniques and online safety.
- **Interactive Quiz:** Tests users' understanding of phishing awareness.

## Application Screenshots

### 1. Security Dashboard
![PhishLens Dashboard](screenshots/01-dashboard.png)

### 2. Scan History
![Scan History](screenshots/02-scan-history.png)

### 3. Email Analyzer
![Email Analyzer](screenshots/03-email-analyzer.png)

### 4. URL Risk Analysis
![URL Risk Analysis](screenshots/04-url-risk-analysis.png)

### 5. Low Risk URL Analysis
![Low Risk URL](screenshots/05-url-low-risk.png)

### 6. Phishing Awareness Lab
![Phishing Awareness Lab](screenshots/06-awareness-lab.png)

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML5 | Webpage structure |
| CSS3 | Styling and responsive design |
| JavaScript | Interactive functionality |
| SQLite | Database management |
| Chart.js | Dashboard data visualization |
| Git & GitHub | Version control and project hosting |
| Render | Application deployment |

## Project Structure

```text
PhishLens/
│
├── static/
│   ├── style.css
│   └── script.js
│
├── templates/
│   └── index.html
│
├── screenshots/
│   ├── 01-dashboard.png
│   ├── 02-scan-history.png
│   ├── 03-email-analyzer.png
│   ├── 04-url-risk-analysis.png
│   ├── 05-url-low-risk.png
│   └── 06-awareness-lab.png
│
├── app.py
├── scanner.py
├── email_scanner.py
├── database.py
├── test_scanner.py
├── test_email.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sharanyaambeti-prog/PhishLens.git
```

### 2. Navigate to the project directory

```bash
cd PhishLens
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000/
```

## Testing

PhishLens includes unit tests for URL scanning and email analysis.

Run URL scanner tests:

```bash
python -m unittest test_scanner.py -v
```

Run email analyzer tests:

```bash
python -m unittest test_email.py -v
```

## How It Works

1. The user enters a URL or email content.
2. The application analyzes the submitted input using predefined detection rules.
3. Suspicious indicators are identified.
4. A risk score is calculated based on the detected indicators.
5. The application displays the risk classification and reasons.
6. Scan results are stored in the SQLite database for history and dashboard statistics.

## Limitations

- PhishLens uses rule-based detection and does not use machine learning.
- It does not perform live threat-intelligence or website reputation checks.
- Risk scores are indicative and do not guarantee that a URL or email is safe or malicious.
- SQLite data on the free hosting environment may be lost when the service restarts or is redeployed.

## Future Scope

- Integration with live threat-intelligence APIs.
- Machine-learning-based phishing detection.
- Domain reputation and blacklist checking.
- Improved email header analysis.
- Enhanced reporting and analytics.

## Author

**Sharanya Ambeti**

Computer Engineering Student

---

*PhishLens is an educational cybersecurity project developed to promote phishing detection awareness and safer online practices.*