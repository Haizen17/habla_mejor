import random
import re
import speech_recognition as sr
from googletrans import Translator

words_by_level = {
    "facil": [
        "gato", "perro", "manzana", "leche", "sol",
        "agua", "casa", "libro", "mesa", "silla",
        "verde", "rojo", "pan", "lluvia", "puerta"
    ],
    "medio": [
        "banano", "escuela", "amigo", "ventana", "amarillo",
        "cocina", "playa", "reloj", "zapato", "camisa",
        "puente", "mercado", "espejo", "nube", "jardin"
    ],
    "dificil": [
        "tecnologia", "universidad", "informacion", "pronunciacion", "imaginacion",
        "desayuno", "biblioteca", "temperatura", "pensamiento", "mariposa",
        "montaña", "aventura", "calendario", "chocolate", "electricidad"
    ]
}

def limpiar(texto):
    return re.sub(r"[^\w\s]", "", texto.strip().lower())

def main():
    recognizer = sr.Recognizer()
    recognizer.pause_threshold = 1.5
    translator = Translator()
    max_errores = 3
    palabras_usadas = set()

    print("🎙️ === JUEGO DE PRONUNCIACIÓN (ES -> EN) ===")
    print("Decí la palabra en inglés. Cada acierto suma 10 pts (+5 si venís en racha 🔥).")

    with sr.Microphone() as source:
        print("Calibrando micrófono un segundo...")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        while True:
            modo = input("\n🎚️ Elegí dificultad (facil, medio, dificil), 'aleatorio' o 'salir': ").strip().lower()

            if modo == "salir":
                print("👋 ¡Nos vemos la próxima!")
                break

            if modo == "aleatorio":
                pool = [palabra for lista in words_by_level.values() for palabra in lista]
            elif modo in words_by_level:
                pool = words_by_level[modo].copy()
            else:
                print("⚠️ Opción no válida. Probá con facil, medio, dificil, aleatorio o salir.")
                continue

            pendientes = [p for p in pool if p not in palabras_usadas]
            if not pendientes:
                print(f"🔄 Ya practicaste todas las palabras de '{modo}'. Reiniciando ese grupo...")
                palabras_usadas.difference_update(pool)
                pendientes = pool.copy()

            random.shuffle(pendientes)
            total_palabras = len(pendientes)
            errores = 0
            aciertos = 0
            puntos = 0
            racha = 0
            salio_manual = False

            while pendientes and errores < max_errores:
                palabra_es = pendientes[0]
                try:
                    palabra_en = limpiar(translator.translate(palabra_es, src="es", dest="en").text)
                except Exception as e:
                    print("⚠️ Error al traducir la palabra:", e)
                    salio_manual = True
                    break

                hechas = total_palabras - len(pendientes) + 1
                print(f"\n📌 [{hechas}/{total_palabras}] Palabra: '{palabra_es}' | ⭐ Puntos: {puntos} | 🔥 Racha: {racha} | ❌ Errores: {errores}/{max_errores}")
                accion = input("Enter para hablar, 'otra' para mandarla al final, o 'salir': ").strip().lower()

                if accion == "salir":
                    salio_manual = True
                    break
                if accion == "otra":
                    if len(pendientes) > 1:
                        pendientes.append(pendientes.pop(0))
                    else:
                        print("Es la última palabra que queda en la lista.")
                    continue

                print("🎤 Hablá ahora en inglés...")
                try:
                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                    recognized = limpiar(recognizer.recognize_google(audio, language="en-US"))
                    print("🗣️ Dijiste en inglés:", recognized)

                    if recognized == palabra_en:
                        aciertos += 1
                        racha += 1
                        bonus = 5 if racha >= 2 else 0
                        puntos += 10 + bonus
                        print(f"✅ ¡Bien! +{10 + bonus} pts" + (" (bonus de racha 🔥)" if bonus else ""))
                    else:
                        errores += 1
                        racha = 0
                        print(f"❌ Incorrecto. Se esperaba '{palabra_en}'.")

                    palabras_usadas.add(pendientes.pop(0))

                except sr.WaitTimeoutError:
                    errores += 1
                    racha = 0
                    print(f"⏱️ No se detectó voz. La palabra era '{palabra_en}'.")
                    palabras_usadas.add(pendientes.pop(0))
                except sr.UnknownValueError:
                    errores += 1
                    racha = 0
                    print(f"🤔 No se entendió el audio. La palabra era '{palabra_en}'.")
                    palabras_usadas.add(pendientes.pop(0))
                except sr.RequestError as e:
                    print("⚠️ Error con el servicio de reconocimiento de voz:", e)
                    salio_manual = True
                    break

            if not pendientes and not salio_manual:
                print(f"\n🏆 ¡Muy bien, trabajo terminado! Completaste el modo '{modo}'.")
            else:
                print(f"\n🛑 Ronda terminada ({modo}).")

            print(f"📊 Aciertos: {aciertos}/{total_palabras} | Errores: {errores}/{max_errores} | ⭐ Puntaje final: {puntos} pts")

            seguir = input("\n¿Querés seguir practicando con otro nivel o modo aleatorio? (si/no): ").strip().lower()
            if seguir not in ("si", "sí", "s"):
                print("👏 ¡Buen trabajo! Hasta la próxima.")
                break

if __name__ == "__main__":
    main()
