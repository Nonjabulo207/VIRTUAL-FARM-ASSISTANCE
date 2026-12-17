"""A small Flask server for the Virtual Farm Assistant."""

import base64
import os

from flask import Flask, jsonify, request, send_from_directory
from openai import OpenAI

app = Flask(__name__)


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/<filename>")
def website_files(filename):
    if filename not in ["style.css", "script.js"]:
        return "Not found", 404
    return send_from_directory(".", filename)


@app.route("/api/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/api/diagnose", methods=["POST"])
def diagnose():
    api_key = os.environ.get("OPENAI_API_KEY")

    if not api_key:
        return jsonify({"error": "The OPENAI_API_KEY has not been set."}), 503

    category = request.form.get("category", "")
    item_name = request.form.get("name", "")
    symptoms = request.form.get("symptoms", "")
    photo = request.files.get("photo")

    if not category or not item_name or not symptoms:
        return jsonify({"error": "Please complete all the required fields."}), 400

    prompt = f"""
You are FarmWise, a careful virtual farm health assistant helping a farmer with
crop or livestock triage. Analyse the reported observations and any attached
photo together. Never identify a condition with certainty from an image alone.

Category: {category}
Crop or animal: {item_name}
Symptoms reported by the farmer: {symptoms}

Give a practical response in simple English with exactly these headings:
Possible problem
Why it may fit
Recommended actions
Warning signs
What to record for follow-up

Use simple English. Do not claim that the condition is confirmed. Do not give
medicine names, pesticide amounts or treatment doses. Prioritise isolation,
hygiene, monitoring and professional confirmation. Tell the farmer whether a
veterinarian or agricultural extension officer is the appropriate next contact.
"""

    message_content = [{"type": "input_text", "text": prompt}]

    # Add the photo to the same message when the farmer uploaded one.
    if photo and photo.filename:
        allowed_types = ["image/jpeg", "image/png", "image/webp"]

        if photo.mimetype not in allowed_types:
            return jsonify({"error": "Please upload a JPG, PNG or WEBP image."}), 400

        photo_bytes = photo.read()

        if len(photo_bytes) > 5 * 1024 * 1024:
            return jsonify({"error": "The photo must be smaller than 5 MB."}), 400

        encoded_photo = base64.b64encode(photo_bytes).decode("utf-8")
        photo_url = f"data:{photo.mimetype};base64,{encoded_photo}"
        message_content.append(
            {"type": "input_image", "image_url": photo_url, "detail": "low"}
        )

    try:
        client = OpenAI(api_key=api_key)
        response = client.responses.create(
            model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
            input=[{"role": "user", "content": message_content}],
            max_output_tokens=350,
        )
        return jsonify({"answer": response.output_text})
    except Exception as error:
        print("OpenAI error:", error)
        return jsonify({"error": "The AI service is unavailable. Please try again."}), 502


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5050"))
    app.run(host="0.0.0.0", port=port)
