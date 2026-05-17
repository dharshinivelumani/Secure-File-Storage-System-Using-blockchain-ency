from flask import Flask, render_template, request
import os
from encryption import encrypt_file
from hashing import generate_hash

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():

    file = request.files['file']

    if file:

        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)

        file.save(filepath)

        encrypt_file(filepath)

        file_hash = generate_hash(filepath)

        print(file_hash)

        return "File Uploaded Successfully and Encrypted"

if __name__ == '__main__':
    app.run(debug=True)