# src/app.py
from flask import Flask, render_template, request
from src.database import insert_post

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        description = request.form['description']
        image_path = request.form.get('image_path')
        audio_path = request.form.get('audio_path')
        insert_post(description, image_path, audio_path)
        return "Post added successfully!"
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)