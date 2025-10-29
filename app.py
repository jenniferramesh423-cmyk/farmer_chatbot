from flask import Flask, render_template, request, jsonify
from deep_translator import GoogleTranslator
from gtts import gTTS
from langdetect import detect
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get', methods=['POST'])
def get_bot_response():
    try:
        user_input = request.form['msg']

        # Step 1: Detect the input language automatically
        detected_lang = detect(user_input)

        # Step 2: Translate user input to English for processing
        translated = GoogleTranslator(source='auto', target='en').translate(user_input)
        english_text = translated.lower()

        # Step 3: Basic chatbot logic
        if "fertilizer" in english_text or "உரம்" in english_text or "खाद" in english_text:
            reply = "Use NPK fertilizer based on your soil test."
        elif "pest" in english_text or "பூச்சி" in english_text or "कीट" in english_text:
            reply = "Use organic pest control like neem oil spray."
        elif "weather" in english_text or "மழை" in english_text or "मौसम" in english_text:
            reply = "Check the weather forecast before irrigation."
        elif "price" in english_text or "விலை" in english_text or "भाव" in english_text:
            reply = "The mandi price varies daily. Please check your nearest market."
        else:
            reply = "I am still learning. Please ask about farming, fertilizer, pest, or weather."

        # Step 4: Translate the reply back to the farmer’s language
        translated_reply = GoogleTranslator(source='en', target=detected_lang).translate(reply)

        # Step 5: Convert reply to voice
        tts = gTTS(translated_reply, lang=detected_lang)
        tts.save("static/voice.mp3")

        return jsonify({"reply": translated_reply, "audio": "static/voice.mp3"})

    except Exception as e:
        print("Error:", e)
        return jsonify({"reply": "Sorry, something went wrong.", "audio": ""})

if __name__ == "__main__":
    app.run(debug=True)
