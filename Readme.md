# Court Case Scraper Web App

This Flask web application allows users to search for court case details from the Indian High Courts ECourts portal by entering case information through a multi-step form. It performs live scraping of case data (with CAPTCHA handling) and displays details such as petitioner/respondent, filing date, status, next hearing date, and available judgments/orders as PDFs.

---

## Features

- Multi-step form for inputting State, District, Case Type, Case Number, Year, and CAPTCHA.
- Live scraping from [High Courts ECourts](https://hcservices.ecourts.gov.in/hcservices/main.php).
- Download available judgment/order PDFs.
- Session management to persist user inputs.
- CAPTCHA support to handle ECourts anti-bot verification.

---

## Prerequisites

- Python 3.8+
- Pip (Python package manager)

---

## Installation

1. Clone this repository or copy the code files.

2. Install required Python packages:

```bash
pip install -r requirements.txt
```

## Create a requirements.txt file with:

```bash
Flask
requests
beautifulsoup4
```


## Ensure you have the following project structure:

```bash
/your-project-folder
│
├── app.py
├── scraper.py
├── requirements.txt
└── templates/
    ├── step1_state.html
    ├── step2_district.html
    ├── step3_init.html
    ├── step4_case_type.html
    ├── step5_case_details.html
    ├── step6_captcha.html
    └── step7_results.html
```

## Running the App

Run the Flask app using:
```bash
python app.py
```

Open your browser and go to: http://127.0.0.1:5000/

## Usage

1. Select State → Next

2. Select District → Next

3. Initialize Session → Next

4. Select Case Type → Next

5. Enter Case Number & Year → Next

6. Enter CAPTCHA (open CAPTCHA image URL, solve and input) → Submit

7. View case details and available judgments/orders.

## Notes

- The app fetches live data from the ECourts website, which requires manual CAPTCHA solving.

- Not all cases may have available judgments or next hearing dates.

- Make sure to enter accurate case details for successful results.

