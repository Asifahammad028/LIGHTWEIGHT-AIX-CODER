import speech_recognition as sr

def transcribe_voice(timeout=5, phrase_time_limit=10, show_logs=True):
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            if show_logs:
                print("🎙️ Adjusting for ambient noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)

            if show_logs:
                print("🎤 Listening... Speak now.")

            audio_data = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)

            if show_logs:
                print("🔍 Processing voice input...")

            text = recognizer.recognize_google(audio_data)
            if show_logs:
                print(f"✅ Transcribed Text: {text}")
            return text

    except sr.WaitTimeoutError:
        return "❌ Listening timed out. No speech detected."
    except sr.UnknownValueError:
        return "❌ Could not understand the audio."
    except sr.RequestError:
        return "❌ Google Speech Recognition API is unavailable or quota exceeded."
    except Exception as e:
        return f"❌ An unexpected error occurred: {str(e)}"
