PhishLens
=========

PhishLens checks links and email text for signs of phishing. It explains why a link was flagged so you can review the warning without opening the page.

I built PhishLens for Design Project II in my cybersecurity degree at Hindustan Institute of Technology and Science.

What it does
------------

- Highlights suspicious parts of a link and common warning signs in email text.
- Checks up to 25 links at a time and exports a report.
- Compares predictions from four models.

[Watch the demo](demo/phishlens-demo.gif) · [View a sample result](docs/screenshots/02-phishing-verdict.png)

Run locally
-----------

Install Docker with Docker Compose. From the project folder, run this command.

    docker compose up -d --build

Open [PhishLens](http://127.0.0.1:8102). Try a sample link and read the reasons behind its score. Leave optional domain lookups off for a local review.

To stop the services, run this command.

    docker compose down

Tests
-----

On macOS or Linux, run these commands from the project folder with Python 3.12.

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m pytest -q
    python -m phishlens.evaluate

The model trains on generated examples. On a separate public dataset, adding rules detected 486 more phishing domains and produced 63 more false alerts. A low score cannot guarantee a link is safe.

[Evaluation guide](docs/evaluation-guide.md) · [Public dataset results](docs/REAL_DATA.md) · [Security notes](SECURITY.md) · [Project overview](PROJECT_OVERVIEW.md)
