from flask import Flask, render_template, request, redirect, url_for, session, flash
import os
from scraper import fetch_case_details

app = Flask(__name__)
app.secret_key = 'your-secret-key'

@app.route('/')
def home():
    return redirect(url_for('step_state'))

@app.route('/step/1_state', methods=['GET', 'POST'])
def step_state():
    states = ["Andhra Pradesh", "Delhi", "Maharashtra", "Tamil Nadu"]
    if request.method == 'POST':
        session['state'] = request.form['state']
        return redirect(url_for('step_district'))
    return render_template('step1_state.html', states=states)

@app.route('/step/2_district', methods=['GET', 'POST'])
def step_district():
    if 'state' not in session:
        return redirect(url_for('step_state'))
    
    districts_map = {
        "Andhra Pradesh": ["Anantapur", "Chittoor"],
        "Delhi": ["New Delhi", "South Delhi"],
        "Maharashtra": ["Mumbai", "Pune"],
        "Tamil Nadu": ["Chennai", "Coimbatore"]
    }

    state = session['state']
    districts = districts_map.get(state, [])

    if request.method == 'POST':
        session['district'] = request.form['district']
        return redirect(url_for('step_init_session'))
    return render_template('step2_district.html', districts=districts)

# STEP 3: INITIALIZING SESSION
@app.route('/step/3_init', methods=['GET', 'POST'])
def step_init_session():
    if 'district' not in session:
        return redirect(url_for('step_district'))

    if request.method == 'POST':
        # Set a session flag that init is done (could do any init work here)
        session['session_initialized'] = True
        return redirect(url_for('step_case_type'))

    return render_template('step3_init.html')  # create this template for this step

@app.route('/step/4_case_type', methods=['GET', 'POST'])
def step_case_type():
    if 'session_initialized' not in session:
        return redirect(url_for('step_init_session'))
        
    case_types = ["Civil", "Criminal", "Family", "Commercial"]
    if request.method == 'POST':
        session['case_type'] = request.form['case_type']
        return redirect(url_for('step_case_details'))
    return render_template('step4_case_type.html', case_types=case_types)

@app.route('/step/5_case_details', methods=['GET', 'POST'])
def step_case_details():
    if request.method == 'POST':
        session['case_number'] = request.form['case_number']
        session['case_year'] = request.form['case_year']
        return redirect(url_for('step_captcha'))
    return render_template('step5_case_details.html')

@app.route('/step/6_captcha', methods=['GET', 'POST'])
def step_captcha():
    if request.method == 'POST':
        session['captcha'] = request.form['captcha']
        return redirect(url_for('step_results'))

    # GET: load captcha image
    try:
        partial = fetch_case_details(
            case_type=session['case_type'],
            case_number=session['case_number'],
            case_year=session['case_year'],
            state=session.get('state'),
            district=session.get('district'),
            captcha=None  # Get captcha URL
        )
        captcha_url = partial.get("captcha_url")
    except Exception as e:
        captcha_url = None
        flash(str(e))
    return render_template('step6_captcha.html', captcha_url=captcha_url)

@app.route('/step/7_results')
def step_results():
    try:
        result = fetch_case_details(
            case_type=session['case_type'],
            case_number=session['case_number'],
            case_year=session['case_year'],
            state=session.get('state'),
            district=session.get('district'),
            captcha=session.get('captcha')
        )
    except Exception as e:
        flash(str(e))
        return redirect(url_for('step_captcha'))
    return render_template('step7_results.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
