import os
import uuid
import json

from flask import render_template, Blueprint, request, flash, redirect, url_for, session
from flask import current_app

from app.ai import analyze_resume
from app.models import ScanResult
from app.parser import extract_text_from_pdf
from app import db

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'resume' not in request.files:
            flash('No file part', 'error')
            return redirect(url_for('main.index'))

        file = request.files['resume']
        job_description = request.form.get('job_description').strip()

        if file.filename == '':
            flash('No selected file', 'error')
            return redirect(url_for('main.index'))

        if not allowed_file(file.filename):
            flash('Invalid file format', 'error')
            return redirect(url_for('main.index'))

        if len(job_description) == 0:
            flash('Job description is empty', 'error')
            return redirect(url_for('main.index'))
        # elif len(job_description) > 500:
        #     flash('Job description is too long', 'error')
        #     return redirect(url_for('main.index'))

        if not 'session_id' in session:
            session['session_id'] = str(uuid.uuid4())

        session['job_description'] = job_description
        filename = f"{uuid.uuid4()}.pdf"
        upload_folder = current_app.config['UPLOAD_FOLDER']
        os.makedirs(upload_folder, exist_ok=True)
        file.save(os.path.join(upload_folder, filename))

        return redirect(url_for('main.analyze', uuid=filename[:-4]))

    return render_template('index.html')

@main.route('/analyze/<uuid>')
def analyze(uuid):
    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], f"{uuid}.pdf")
    text, error = extract_text_from_pdf(filepath)
    if error:
        flash(error, 'error')
        return redirect(url_for('main.index'))

    job_description = session.get('job_description')
    return render_template('analyze.html', uuid=uuid, resume_text =text, job_description=job_description)

def allowed_file(filename):
    return '.' in filename and \
        filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']

@main.route('/analyze/<uuid>/run', methods=['POST'])
def run_analysis(uuid):
    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], f"{uuid}.pdf")
    if not os.path.exists(filepath):
        flash('Resume file not found. Please upload again.', 'error')
        return redirect(url_for('main.index'))

    resume_text, error = extract_text_from_pdf(filepath)
    if error:
        flash(error, 'error')
        return redirect(url_for('main.index'))

    job_description = session.get('job_description')
    if not job_description:
        flash('Session expired. Please upload again.', 'error')
        return redirect(url_for('main.index'))

    # call AI
    result, error = analyze_resume(resume_text, job_description=job_description)
    if error:
        flash(error, 'error')
        return redirect(url_for('main.analyze', uuid=uuid))
    scan = ScanResult(
        uuid=uuid,
        job_description=job_description,
        resume_filename=f"{uuid}.pdf",
        match_score=result['match_score'],
        matching_skills=json.dumps(result['matching_skills']),  # ✅
        missing_skills=json.dumps(result['missing_skills']),  # ✅
        suggestions=json.dumps(result['suggestions']),
        candidate_summary = result['candidate_summary'],
        session_id = session.get('session_id')
    )
    db.session.add(scan)
    db.session.commit()

    # only reaches here if result is valid
    return render_template('results.html', result=result, uuid=uuid)

@main.route('/history')
def history():
    session_id = session.get('session_id')
    scans = ScanResult.query.where(ScanResult.session_id == session_id).order_by(ScanResult.id.desc()).all()
    return render_template('history.html', scans=scans)

@main.route('/results/<uuid>')
def view_result(uuid):
    scan = ScanResult.query.filter_by(uuid=uuid).order_by(ScanResult.id.desc()).first()
    if not scan:
        flash('Scan result not found', 'error')
        return redirect(url_for('main.index'))
    return render_template('results.html', result=scan.get_result_dict(), uuid=uuid)