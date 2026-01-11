import requests
from bs4 import BeautifulSoup
from datetime import datetime
import yagmail
import os
from dotenv import load_dotenv
import sys

# ==============================
# LOAD ENVIRONMENT VARIABLES
# ==============================
load_dotenv()

EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")

if not EMAIL_USER or not EMAIL_PASS:
    print("ERROR: EMAIL_USER or EMAIL_PASS not loaded from .env file")
    sys.exit(1)

# ==============================
# CONFIG
# ==============================
HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

SEARCH_URLS = [
    "https://www.indeed.com/jobs?q=junior+data+analyst+fresher",
    "https://www.indeed.com/jobs?q=entry+level+data+analyst",
]

# ==============================
# FETCH JOBS
# ==============================
def fetch_jobs():
    jobs = []

    for url in SEARCH_URLS:
        try:
            response = requests.get(url, headers=HEADERS, timeout=15)
            soup = BeautifulSoup(response.text, "html.parser")

            for job in soup.select(".job_seen_beacon"):
                title = job.select_one("h2 span")
                company = job.select_one(".companyName")
                link = job.select_one("a")

                if title and link:
                    job_title = title.text.strip()
                    job_company = company.text.strip() if company else "Unknown"
                    job_link = "https://www.indeed.com" + link["href"]

                    jobs.append(
                        f"{job_title}\n{job_company}\n{job_link}"
                    )
        except Exception as e:
            print("ERROR fetching jobs:", e)

    # Remove duplicates
    return list(dict.fromkeys(jobs))[:25]

# ==============================
# SEND EMAIL
# ==============================
def send_email(jobs):
    try:
        yag = yagmail.SMTP(
            user=EMAIL_USER,
            password=EMAIL_PASS
        )

        if jobs:
            body = "\n\n----------------------\n\n".join(jobs)
        else:
            body = "No new Junior / Fresher Data Analyst jobs found today."

        subject = f"Daily Data Analyst Jobs — {datetime.now().strftime('%d %b %Y')}"

        yag.send(
            to=EMAIL_USER,
            subject=subject,
            contents=body
        )

        print("SUCCESS: Email sent")

    except Exception as e:
        print("EMAIL ERROR:", e)
        sys.exit(1)

# ==============================
# MAIN
# ==============================
def main():
    jobs = fetch_jobs()
    send_email(jobs)

if __name__ == "__main__":
    main()
