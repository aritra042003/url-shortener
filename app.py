from flask import Flask, request, redirect, render_template, jsonify
from models import init_db, insert_url, get_long_url, get_existing_short_code
from utils import generate_short_code

app = Flask(__name__)

init_db()

BASE_URL = "http://localhost:5000/"

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/shorten', methods=['POST'])
def shorten_url():
    data = request.form
    long_url = data.get('long_url')

    # Check if already exists
    existing_code = get_existing_short_code(long_url)
    if existing_code:
        short_url = BASE_URL + existing_code
        return jsonify({'short_url': short_url})

    short_code = generate_short_code()
    insert_url(short_code, long_url)

    short_url = BASE_URL + short_code
    return jsonify({'short_url': short_url})

@app.route('/<short_code>')
def redirect_url(short_code):
    long_url = get_long_url(short_code)
    if long_url:
        return redirect(long_url)
    return "Short URL not found", 404

if __name__ == '__main__':
    app.run(debug=True)
