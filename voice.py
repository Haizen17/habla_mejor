import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator, LANGUAGES # Agregamos LANGUAGES

duration = 5  # segundos de grabación
sample_rate = 44100
recognizer = sr.Recognizer()
translator = Translator()

# EXTRA 1: Mostrar lista de idiomas compatibles
print("📋 Idiomas disponibles:", LANGUAGES)
print("-" * 40)

# EXTRA 2: Bucle para grabar varias veces
while True:
    print("\n🎙 Habla ahora...")
    recording = sd.rec(
      int(duration * sample_rate),
      samplerate=sample_rate,
      channels=1,
      dtype="int16")
    sd.wait()

    wav.write("output.wav", sample_rate, recording)
    print("✅ Grabación completa, ahora reconociendo...")

    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="es")
        print("📝 Dijiste:", text)

        # DESAFÍO PRINCIPAL: Pedir idioma y traducir
        lang = input("¿A qué idioma debo traducir? (ej., 'en' – inglés, 'it' – italiano): ")
        translated = translator.translate(text, dest=lang)
        print(f"🌍 Traducción al {lang}:", translated.text)

    except sr.UnknownValueError:
        print("❌ No se pudo reconocer el habla.")
    except sr.RequestError as e:
        print(f"❌ Error del servicio: {e}")
    except ValueError:
        print("❌ Código de idioma no válido.")

    # Preguntar si quiere volver a empezar
    continuar = input("\n¿Quieres traducir otra frase? (s/n): ")
    if continuar.lower() != 's':
        print("👋 ¡Hasta luego!")
        break
