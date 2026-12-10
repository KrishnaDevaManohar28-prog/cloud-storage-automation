import os
import uuid
import boto3
from flask import Flask, request, render_template, flash, redirect, url_for
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "replace-this-demo-secret")
BUCKET_NAME = os.environ["UPLOAD_BUCKET"]
ALLOWED = {"txt", "pdf", "png", "jpg", "jpeg"}
MAX_SIZE = 5 * 1024 * 1024
s3 = boto3.client("s3")

@app.route("/", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        file = request.files.get("file")
        if not file or not file.filename:
            flash("Please choose a file.")
            return redirect(url_for("upload"))
        filename = secure_filename(file.filename)
        if "." not in filename or filename.rsplit(".", 1)[1].lower() not in ALLOWED:
            flash("Unsupported file type.")
            return redirect(url_for("upload"))
        data = file.read(MAX_SIZE + 1)
        if len(data) > MAX_SIZE:
            flash("Maximum file size is 5 MB.")
            return redirect(url_for("upload"))
        key = f"uploads/{uuid.uuid4().hex}-{filename}"
        try:
            s3.put_object(Bucket=BUCKET_NAME, Key=key, Body=data)
            flash("Upload successful. Check your confirmed SNS email subscription.")
        except Exception:
            app.logger.exception("S3 upload failed")
            flash("Upload failed. Check IAM permissions and logs.")
    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
