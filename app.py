from flask import Flask, render_template, request
from models import init_db, log_query
from court_scraper import scrape_case_details
from dotenv import load_dotenv
import os

load_dotenv()
app = Flask(__name__)
init_db()

@app.route('/')
def home():
    return render_template('form.html')

@app.route('/fetch', methods=['POST'])
def fetch():
    case_type = request.form['case_type']
    case_number = request.form['case_number']
    year = request.form['year']

    try:
        data = scrape_case_details(case_type, case_number, year)
        log_query(case_type, case_number, year, data['raw_html'])
        return render_template('result.html', **data)
    except Exception as e:
        return f"<h3>Error: {str(e)}</h3>"

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)

