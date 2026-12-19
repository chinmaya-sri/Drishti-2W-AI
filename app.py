from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from detection.video_processor import VideoProcessor
import os

app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = "static/uploads"
app.config["MAX_CONTENT_LENGTH"] = 100 * 1024 * 1024

ALLOWED_EXTENSIONS = {"mp4", "avi", "mov", "mkv"}


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze_video():

    if "video" not in request.files:
        return jsonify({"error": "No video uploaded"}), 400

    video = request.files["video"]

    if video.filename == "":
        return jsonify({"error": "Please select a video"}), 400

    if not allowed_file(video.filename):
        return jsonify({"error": "Unsupported video format"}), 400

    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    filename = secure_filename(video.filename)
    video_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    video.save(video_path)

    try:
        processor = VideoProcessor()
        results = processor.process_video(video_path)

        return jsonify({
            "message": "Video analysis completed",
            "results": results
        })

    except Exception as error:
        return jsonify({"error": str(error)}), 500

    finally:
        if os.path.exists(video_path):
            os.remove(video_path)


if __name__ == "__main__":
    app.run(debug=True)