import json
from datetime import datetime
from . import db

class ScanResult(db.Model):
    __tablename__ = 'scan_results'

    id = db.Column(db.Integer, primary_key=True)
    uuid = db.Column(db.String(36), unique=True, nullable=False)
    job_description = db.Column(db.Text, nullable=False)
    resume_filename = db.Column(db.String(100), nullable=False)
    match_score = db.Column(db.Integer, nullable=False)
    matching_skills = db.Column(db.Text, nullable=False) # stored as JSON string
    missing_skills = db.Column(db.Text, nullable=False)
    suggestions = db.Column(db.Text, nullable=False)
    candidate_summary = db.Column(db.Text, nullable=False)
    session_id = db.Column(db.String(36), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def get_result_dict(self):
        return {
            'match_score': self.match_score,
            'matching_skills': json.loads(self.matching_skills),
            'missing_skills': json.loads(self.missing_skills),
            'suggestions': json.loads(self.suggestions),
            'candidate_summary': self.candidate_summary,
            'session_id': self.session_id,
        }