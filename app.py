from flask import Flask, request, jsonify, render_template
from voice_text import analyze_message, voice_detection

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/check_text", methods=["POST"])
def check_text():
    data = request.json
    msg = data.get("message")
    resut = analyze_message(msg)
    return jsonify(resut)

@app.route("/check_voice", methods=["POST"])
def check_voice():
    result = voice_detection()
    return jsonify(result)    

    result = analyze_message(msg)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)