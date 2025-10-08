import json
import requests
from bs4 import BeautifulSoup

def fetch_case_details(case_type, case_number, case_year, state=None, district=None, captcha=None):
    return fetch_case_live_highcourt(case_type, case_number, case_year, state, district, captcha)

def fetch_case_live_highcourt(case_type, case_number, case_year, state=None, district=None, captcha=None):
    session = requests.Session()
    url = "https://hcservices.ecourts.gov.in/hcservices/main.php"
    resp = session.get(url, timeout=10)
    soup = BeautifulSoup(resp.text, "html.parser")

    captcha_img = soup.find("img", {"id": "CaptchaImage"})
    captcha_url = None
    if captcha_img:
        captcha_url = requests.compat.urljoin(url, captcha_img["src"])
        if not captcha:
            # Return captcha image URL if captcha input is not provided yet
            return {"captcha_url": captcha_url}

    # Collect all hidden form inputs
    data = {h["name"]: h.get("value", "") for h in soup.find_all("input", {"type": "hidden"}) if h.has_attr("name")}

    data.update({
        "caseType": case_type,
        "caseNumber": case_number,
        "caseYear": case_year,
        "txtCaptcha": captcha or "",
        "search": "Go"
    })

    form = soup.find("form")
    action = form["action"] if form and form.has_attr("action") else ""
    post_url = requests.compat.urljoin(url, action)
    resp2 = session.post(post_url, data=data, timeout=10)
    soup2 = BeautifulSoup(resp2.text, "html.parser")

    def safe_get_text(elem_id):
        el = soup2.find("span", id=elem_id)
        return el.get_text(strip=True) if el else None

    parties = {
        "petitioner": safe_get_text("lblPetitioner"),
        "respondent": safe_get_text("lblRespondent")
    }

    judgments = []
    for a in soup2.select("a[href$='.pdf']"):
        judgments.append({
            "title": a.get_text(strip=True),
            "pdf_url": requests.compat.urljoin(post_url, a["href"])
        })

    return {
        "parties": parties,
        "filing_date": safe_get_text("lblFilingDate"),
        "status": safe_get_text("lblStatus"),
        "next_hearing": safe_get_text("lblNextDate"),
        "judgments": judgments,
        "raw_response": resp2.text
    }
