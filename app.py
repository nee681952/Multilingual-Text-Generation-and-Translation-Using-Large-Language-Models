from flask import Flask, render_template, request
from transformers import pipeline
from deep_translator import GoogleTranslator

app = Flask(__name__)

# Translation models
translator_en_fr = pipeline("translation", model="Helsinki-NLP/opus-mt-en-fr")
translator_en_hi = pipeline("translation", model="Helsinki-NLP/opus-mt-en-hi")

# Text generation model
generator = pipeline("text-generation", model="gpt2")


@app.route("/", methods=["GET", "POST"])
def index():
    output = ""

    if request.method == "POST":
        text = request.form["text"]
        task = request.form["task"]

        if task == "en_fr":
            output = translator_en_fr(text)[0]["translation_text"]

        elif task == "en_hi":
            output = translator_en_hi(text)[0]["translation_text"]

        elif task == "en_kn":
            output = GoogleTranslator(source='en', target='kn').translate(text)

        elif task == "en_te":
            output = GoogleTranslator(source='en', target='te').translate(text)

        elif task == "en_ta":
            output = GoogleTranslator(source='en', target='ta').translate(text)

        elif task == "generate":
            output = generator(text, max_length=60)[0]["generated_text"]

    return render_template("index.html", output=output)


if __name__ == "__main__":
    app.run(debug=True)