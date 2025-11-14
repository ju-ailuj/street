from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI
import base64

app = Flask(__name__)
CORS(app)

client = OpenAI(api_key="SUA_KEY_AQUI")

@app.route("/generate", methods=["POST"])
def generate_image():
    data = request.json
    prompt = data.get("prompt")

    result = client.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        size="1024x1024"
    )

    image_base64 = result.data[0].b64_json

    return jsonify({"image": image_base64})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
