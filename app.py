from flask import Flask, render_template, request, jsonify
import os
from parser.sections import parse_resume

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "uploads"

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["resume"]
        path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(path)

        data = parse_resume(path)
        return jsonify(data)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
