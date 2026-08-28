from flask import Flask, jsonify, render_template, Blueprint, request
from app.database import SessionLocal
from app.models.video import Videos
router = Blueprint("router", __name__)

@router.route("/")
def main():
    with SessionLocal() as session:
        videos = session.query(Videos).all()
    return render_template(
        "main.html",
        videos=videos
    )

@router.route("/upload", methods = ["GET", "POST"])
def upload():
    if request.method == "POST":
        title = request.form.get("title")
        description = request.form.get("description")
        video = request.form.get("video")


        new_video = Videos(
            id=1,
            title=title,
            description=description,
            filename=123,
            uid=123123,
            object_name='qwerty',
        )

        with SessionLocal() as session:
            session.add(new_video)

            session.commit()

    return render_template("upload.html")