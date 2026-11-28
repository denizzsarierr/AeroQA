from flask import Blueprint, jsonify, render_template

main = Blueprint("main", __name__)


@main.get("/")
def index():
    return render_template("index.html")


@main.get("/api/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "ApronQA",
        "version": "0.1.0"
    }), 200
