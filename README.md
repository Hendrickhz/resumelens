# ResumeLens

ResumeLens is a Flask web app that analyzes a PDF resume against a job description. It extracts text from the uploaded resume, sends the resume and job description to Groq, and returns a match score, matching skills, missing skills, suggestions, and a candidate summary.

## Features

- Upload a PDF resume.
- Paste a job description.
- Preview extracted resume text before analysis.
- Generate AI-powered resume feedback.
- Store scan history for the current browser session.
- View previous scan results.

## Tech Stack

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- pdfplumber
- Groq API
- Tailwind CSS CDN
- Gunicorn for production

## Project Structure

```text
ResumeLens/
+-- app/
|   +-- templates/
|   |   +-- analyze.html
|   |   +-- base.html
|   |   +-- history.html
|   |   +-- index.html
|   |   +-- results.html
|   +-- __init__.py
|   +-- ai.py
|   +-- models.py
|   +-- parser.py
|   +-- routes.py
+-- config.py
+-- requirements.txt
+-- run.py
+-- Procfile
+-- render.yaml
```

## Requirements

- Python 3.11 or newer
- A Groq API key

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
SECRET_KEY=replace_with_a_long_random_secret
```

Optional values:

```env
UPLOAD_FOLDER=uploads
```

## Running Locally

Start the Flask app:

```bash
python run.py
```

Then open:

```text
http://127.0.0.1:5000
```

## How It Works

1. The user uploads a PDF resume and submits a job description.
2. The app saves the PDF and job description temporarily.
3. `pdfplumber` extracts text from the PDF.
4. The user previews the extracted resume text.
5. The app sends the resume text and job description to Groq.
6. The AI response is parsed as JSON.
7. Results are saved in SQLite and shown to the user.

## Configuration

Main settings live in `config.py`:

```python
MAX_CONTENT_LENGTH = 2 * 1024 * 1024
ALLOWED_EXTENSIONS = {'pdf'}
MAX_RESUME_LENGTH = 12000
MAX_JOB_DESC_LENGTH = 8000
```

The upload size limit is currently 2 MB. Resume and job description text are truncated before being sent to the AI provider.

## Deployment Notes

The included `render.yaml` is configured for Render:

```yaml
buildCommand: pip install -r requirements.txt
startCommand: gunicorn run:app
```

Required production environment variables:

```env
GROQ_API_KEY=your_groq_api_key_here
SECRET_KEY=replace_with_a_long_random_secret
```

## Troubleshooting

If the app cannot read a PDF, the file may be scanned or image-based. This app currently supports text-based PDFs.

If analysis fails after changing dependencies, fully restart the Flask server so Python reloads the installed packages.

## License

No license has been specified yet.
