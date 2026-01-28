from flask import Flask, request, jsonify
from flask_cors import CORS
from google.cloud import speech
from dotenv import load_dotenv
import datetime, os

load_dotenv()
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = os.getenv("GOOGLE_CREDS")

app = Flask(__name__)
CORS(app)
app.config["UPLOAD_FOLDER"] = "audio"
os.makedirs("audio", exist_ok=True)

# Multilingual date mapping
DATE_KEYWORDS = {
    "today": 0, "yesterday": 1,
    "hier": 1, "aujourd'hui": 0,
    "ayer": 1, "hoy": 0,
    "ieri": 1, "oggi": 0,
    "heute": 0, "gestern": 1,
    "இன்று": 0, "நேற்று": 1
}

def parse_text(text):
    words = text.lower().replace(",", " ").split()
    result = {}
    for i in range(len(words) - 1):
        if words[i] in DATE_KEYWORDS:
            try:
                count = int(words[i + 1])
                date = (datetime.date.today() - datetime.timedelta(days=DATE_KEYWORDS[words[i]])).isoformat()
                result[date] = result.get(date, 0) + count
            except:
                continue
    return result

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["audio"]
    path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(path)

    client = speech.SpeechClient()
    with open(path, "rb") as f:
        content = f.read()

    audio = speech.RecognitionAudio(content=content)
    config = speech.RecognitionConfig(
        encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
        sample_rate_hertz=44100,
        language_code="en-US"
    )

    response = client.recognize(config=config, audio=audio)
    transcript = " ".join([r.alternatives[0].transcript for r in response.results])
    result = parse_text(transcript)

    return jsonify({
        "transcript": transcript,
        "labels": list(result.keys()),
        "data": list(result.values())
    })

@app.route("/parse", methods=["POST"])
def parse():
    text = request.json.get("text", "")
    result = parse_text(text)
    return jsonify({
        "labels": list(result.keys()),
        "data": list(result.values())
    })

if __name__ == "__main__":
    app.run(debug=True)
