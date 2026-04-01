from flask import Flask, render_template, request, jsonify, session
import os
import cv2
import hashlib
from werkzeug.utils import secure_filename

from model import analyze_media
from blockchain import store_hash, verify_hash

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this to a random secret key

UPLOAD_FOLDER = "uploads"
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route('/')
def home():
    return render_template("index.html")


# =========================
# VERIFY (SMART FLOW)
# =========================
@app.route('/verify', methods=['POST'])
def verify_file():
    file = request.files['file']

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    # Detect file type
    ext = filename.split('.')[-1].lower()

    image_ext = ['jpg', 'jpeg', 'png']
    video_ext = ['mp4', 'avi', 'mov']

    # 🥇 Blockchain check
    verified = verify_hash(filepath)

    # =========================
    # 📸 IMAGE PROCESSING
    # =========================
    if ext in image_ext:
        img = cv2.imread(filepath)

        result = analyze_media(img)

        # Calculate hash and store in session
        with open(filepath, 'rb') as f:
            file_hash = hashlib.sha256(f.read()).hexdigest()
        session['last_hash'] = file_hash

        os.remove(filepath)  # Clean up

        return jsonify({
            "type": "image",
            "verified": bool(verified),
            "ai_generated": bool(result["ai_generated"]),
            "result": result["result"],
            "confidence": result["confidence"],
            "store_required": not verified,
            "hash": file_hash
        })

    # =========================
    # 🎥 VIDEO PROCESSING
    # =========================
    elif ext in video_ext:
        cap = cv2.VideoCapture(filepath)

        ai_detected = False
        frame_count = 0

        while True:
            ret, frame = cap.read()
            if not ret or frame_count > 10:
                break

            result = analyze_media(frame)

            if result["ai_generated"]:
                ai_detected = True
                break

            frame_count += 1

        cap.release()

        # Calculate hash and store in session
        with open(filepath, 'rb') as f:
            file_hash = hashlib.sha256(f.read()).hexdigest()
        session['last_hash'] = file_hash

        os.remove(filepath)  # Clean up

        return jsonify({
            "type": "video",
            "verified": bool(verified),
            "ai_generated": bool(ai_detected),
            "store_required": not verified,
            "hash": file_hash
        })

    else:
        return jsonify({"error": "Unsupported file type"})

# =========================
# STORE IN BLOCKCHAIN
# =========================
@app.route('/store', methods=['POST'])
def store_on_blockchain():
    if 'last_hash' not in session:
        return jsonify({"error": "No file verified yet. Please verify first."})

    file_hash = session['last_hash']
    
    # Store hash on blockchain
    try:
        transaction_hash = store_hash(file_hash)
        return jsonify({"hash": transaction_hash, "stored": True})
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    app.run(debug=True)