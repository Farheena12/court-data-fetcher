import requests
from bs4 import BeautifulSoup

def scrape_case_details(case_type, case_number, year):
    # These codes correspond to Haryana → Faridabad district
    state_code = 'HR'   # Haryana
    dist_code = 'FBD'   # Faridabad

    search_url = "https://services.ecourts.gov.in/ecourtindia_v6/?p=casestatus/index"

    payload = {
        'state_code': state_code,
        'dist_code': dist_code,
        'court_code': '',            # If left blank usually lists all courts in district
        'case_type': case_type,
        'case_number': case_number,
        'case_year': year,
        'submit': 'Search'
    }

    session = requests.Session()
    response = session.post(search_url, data=payload, headers={"User-Agent": "Mozilla/5.0"})

    if "No Record Found" in response.text:
        raise Exception("No case found")

    soup = BeautifulSoup(response.text, 'html.parser')

    # These selectors should be tested/adjusted per the actual HTML result table
    parties = soup.find('td', string="Petitioner").find_next('td').text.strip()
    filing_date = soup.find('td', string="Filing").find_next('td').text.strip()
    hearing_date = soup.find('td', string="Next Hearing Date").find_next('td').text.strip()
    pdf_tag = soup.find('a', href=True, string="View Order")

    pdf_link = pdf_tag['href'] if pdf_tag else None
    if pdf_link and pdf_link.startswith('/'):
        pdf_link = f"https://services.ecourts.gov.in{pdf_link}"

    return {
        'parties': parties,
        'filing_date': filing_date,
        'hearing_date': hearing_date,
        'pdf_link': pdf_link or "N/A",
        'raw_html': response.text
    }

