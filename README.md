# 📚 Harbor Lane Book Club Tracker

A lightweight **Python** CLI utility designed to automate weekly reading statistics, timestamped report generation, and persistent JSON session history.

## 💡 Why I Built This
I built this tracker to automate repetitive statistical summaries and preserve weekly reading history across sessions without setting up a full database server. Combining `datetime` audit logging with `json` serialization generates both human-readable reports and structured, reloadable session logs.

## ✨ Key Features
* 📊 **Statistical Summary:** Calculates weekly average page counts across member reading logs with input validation.
* 📝 **Automated Reporting:** Appends timestamped human-readable summaries to `minutes.txt` using Python's `datetime` module.
* 💾 **Persistent Session History:** Saves a cumulative list of weekly reading sessions in `club_stats.json` so past data is never overwritten.

## 📂 Project Structure
* 🐍 `book_club_tracker.py` — Core script that computes reading averages, formats timestamps, and writes output logs.
* 📄 `minutes.txt` *(auto-generated on first run)* — Plain-text summary report with audit timestamps.
* 🗄️ `club_stats.json` *(auto-generated on first run)* — Structured JSON history of all recorded weekly sessions.
* ⚖️ `LICENSE` — MIT License governing the project (visible in the repository).

## 🚀 Quick Start & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/revaldowilliams9-creator/harbor-lane-book-club.git
   cd harbor-lane-book-club
   ```

2. **Run the tracker:**
   ```bash
   python book_club_tracker.py
   ```

3. **Example output:**
   ```text
 <img width="332" height="107" alt="image" src="https://github.com/user-attachments/assets/93f07bf8-1a0a-49f3-be64-66424cadee6c" />

   ```
