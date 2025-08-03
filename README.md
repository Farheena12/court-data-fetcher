# Court-Data Fetcher & Mini-Dashboard

## Overview
Fetches Indian court case metadata and orders via a simple form UI.

## Features
- Inputs: Case Type, Number, Year
- Outputs: Parties, Hearing date, PDF order
- Uses SQLite for logging
- Dockerized Flask app

## Run Locally

```bash
pip install -r requirements.txt
python app.py
