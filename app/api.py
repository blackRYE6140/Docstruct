from flask import Flask, request, jsonify
from app.parser import parse_pdf
from app.cleaner import normalize

app = Flask(__name__)

@app.route("/parse", methods=["POST"])
def parse():
    file = request.files["pdf"]
    data = parse_pdf(file)
    clean = normalize(data)
    return jsonify(clean)

if __name__ == "__main__":
    app.run(debug=True)
