from flask import Flask, render_template, request, redirect, url_for
import os
import random
from werkzeug.utils import secure_filename

app = Flask(__name__)
UPLOAD_FOLDER='static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

CLASS_NAMES = ['Eosinophil', 'Lymphocyte', 'Monocyte', 'Neutrophil']

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return redirect(request.url)
    file = request.files['file']
    if file.filename == '':
        return redirect(request.url)

    if file:
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)

        # Fake prediction (for demo purpose)
        label = random.choice(CLASS_NAMES)
        confidence = round(random.uniform(85, 99), 2)

        return render_template('result.html',
                               label=label,
                               confidence=confidence,
                               user_image=filename)

    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
