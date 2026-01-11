# Job Automation Script

This project automates the process of fetching **Junior/Fresher Data Analyst job listings** from websites (like Indeed) and sending them via email daily. It also tracks contributions in GitHub automatically.

## Features

- Scrapes job listings every day using Python and Selenium.
- Sends an email with the latest jobs to your Gmail account.
- Fully automated daily run with Windows Task Scheduler.
- Uses `.env` file for storing sensitive credentials safely.
- Tracks project changes in GitHub for contribution activity (green squares).

## Setup Instructions

1. Clone the repository:
```bash
git clone https://github.com/yourusername/job_automation.git
