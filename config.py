import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_FOLDER = os.path.join(
    BASE_DIR, "static", "uploads"
)

RESULT_FOLDER = os.path.join(
    BASE_DIR, "results"
)

ALLOWED_EXTENSIONS = {
    "mp4",
    "avi",
    "mov",
    "mkv"
}

MAX_VIDEO_SIZE = 100 * 1024 * 1024