from flask import Flask, render_template, request, send_file
import cv2
import numpy as np
import os

app = Flask(__name__)

UPLOAD_FOLDER = "static"
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file = request.files['image']
        if file:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], 'uploaded.jpg')
            file.save(filepath)

            # Load image
            image = cv2.imread(filepath)

            # Simulate a fixed signature area — bottom-center
            h, w = image.shape[:2]
            start_point = (int(w * 0.3), int(h * 0.75))
            end_point = (int(w * 0.7), int(h * 0.85))

            # Apply blur to region
            blurred_region = cv2.GaussianBlur(image[start_point[1]:end_point[1], start_point[0]:end_point[0]], (35, 35), 0)
            image[start_point[1]:end_point[1], start_point[0]:end_point[0]] = blurred_region

            redacted_path = os.path.join(app.config['UPLOAD_FOLDER'], 'redacted.jpg')
            cv2.imwrite(redacted_path, image)

            return send_file(redacted_path, as_attachment=True)

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
