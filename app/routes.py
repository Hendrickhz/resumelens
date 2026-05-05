from flask import render_template, Blueprint
from flask import current_app

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def index():
    return render_template('index.html')

@main.route('/analyze/<uuid>')
def analyze(uuid):
    return render_template('analyze.html', uuid=uuid)

def allowed_file(filename):
    return '.' in filename and \
        filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']