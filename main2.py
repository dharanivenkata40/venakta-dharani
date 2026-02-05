from flask import Flask, request
from google import genai

client = genai.Client(api_key="AIzaSyC4UiSRH5c1_E61izbO4jFBMBUu6QPoXJs")

app = Flask(__name__)


@app.route("/", methods=["POST"])
def chat():
    return client.models.generate_content(
        model="DHARANI MODEL AI",
        contents=request.json["msg"]
    ).text

app.run(port=5002)