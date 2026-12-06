# Log Analyzer

A lightweight, full-stack Python log monitoring and analysis pipeline. It streams JSON log files line-by-line without overloading memory, stores parsed records in SQLite, monitors logs in real time for error spikes, archives old logs into `.zip` files, and visualizes log counts on a password-protected Flask dashboard.

## Features

- **Memory-Safe Log Parsing:** Streams `.jsonl` files line-by-line with graceful error handling for malformed lines.
- **Automated ETL Conversion:** Automatically detects standard `.json` arrays and flattens them into `.jsonl` format.
- **SQLite Storage:** Persists parsed log timestamps, severity levels, and endpoints locally.
- **Live Monitoring & Alerts:** Watches log files in real time (`--watch`) and triggers a critical alert when consecutive `ERROR` logs hit the configured threshold.
- **Log Rotation:** Compresses active log files into timestamped `.zip` archives (`--rotate`) and clears the active file.
- **Protected Web Dashboard:** Visualizes log severity counts with Chart.js behind a `Flask-Login` authentication gate.

## Project Structure

```text
log_analyzer/
├── analyzer.py          # Main CLI engine (parsing, watching, alerting, routing)
├── converter.py         # Converts standard JSON arrays to JSONL
├── rotate_logs.py       # Archives active logs to .zip and clears the file
├── app.py               # Flask web server, API endpoint, and login authentication
├── templates/
│   └── dashboard.html   # Interactive Chart.js dashboard frontend
├── web_logs.jsonl       # Sample JSONL log file
├── standard_logs.json   # Sample standard JSON array log file
└── requirements.txt     # Python dependencies
```

## Setup & Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/log-analyzer.git](https://github.com/YOUR_USERNAME/log-analyzer.git)
   cd log-analyzer
   ```

2. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### CLI Analyzer (`analyzer.py`)

* **Analyze a JSONL file:**
  ```bash
  py analyzer.py --file web_logs.jsonl
  ```
* **Auto-convert and analyze a standard JSON file:**
  ```bash
  py analyzer.py --file standard_logs.json
  ```
* **Filter by severity level:**
  ```bash
  py analyzer.py --file web_logs.jsonl --level ERROR
  ```
* **Start real-time monitoring:**
  ```bash
  py analyzer.py --file web_logs.jsonl --watch
  ```
* **Archive and clear the active log file:**
  ```bash
  py analyzer.py --file web_logs.jsonl --rotate
  ```

### Web Dashboard (`app.py`)

Start the Flask server in a terminal:
```bash
py app.py
```

Open `http://127.0.0.1:5000/` in your browser and sign in with the demo credentials:
* **Username:** `admin`
* **Password:** `secret123`

> **Note:** Credentials and `app.secret_key` are currently hardcoded for local MVP demonstration and should be moved to environment variables before production deployment.