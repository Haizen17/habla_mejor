Juego de Pronunciación (ES -> EN)

Juego de consola en Python para practicar pronunciación en inglés. Muestra una palabra en español, la traduce automáticamente al inglés y evalúa lo que decís por micrófono.

Características

• Niveles de dificultad: facil, medio, dificil (15 palabras cada uno, 45 en total) y modo aleatorio.
• Sin repeticiones: recuerda las palabras ya jugadas en la sesión y reinicia el grupo solo cuando lo completás.
• Puntaje y racha: cada acierto suma 10 puntos y, desde el segundo acierto seguido, agrega +5 de bonus.
• Control en ronda: permite hablar (Enter), mandar la palabra al final (otra) o salir (salir), con un máximo de 3 errores.

Requisitos

• Python 3.9 o superior
• Micrófono funcionando
• Conexión a internet (para traducción y reconocimiento de voz)

Instalación

1. Cloná el repositorio y entrá a la carpeta:
bash
git clone <URL_DE_TU_REPO>
cd <NOMBRE_DE_LA_CARPETA>
Usa el código con precaución.
2. Instalá las dependencias:
bash
pip install SpeechRecognition googletrans PyAudio

Uso en VS Code

Abrí el archivo del juego (por ejemplo, juego.py) y ejecutalo desde la terminal integrada:
bash
python habla_mejor.py