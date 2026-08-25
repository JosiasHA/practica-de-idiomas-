
import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
import random


# ==========================================
# PALABRAS
# Español -> Inglés / Portugués / Italiano
# ==========================================

palabras = {

    "1": {
        "nombre": "Inglés",

        "facil": {
            "casa": "house",
            "perro": "dog",
            "gato": "cat",
            "libro": "book",
            "agua": "water",
            "escuela": "school",
            "carro": "car",
            "comida": "food"
        },

        "normal": {
            "computadora": "computer",
            "ventana": "window",
            "amigo": "friend",
            "mañana": "morning",
            "familia": "family",
            "profesor": "teacher",
            "jardín": "garden",
            "música": "music"
        },

        "dificil": {
            "medio ambiente": "environment",
            "tecnología": "technology",
            "aventura": "adventure",
            "importante": "important",
            "experiencia": "experience",
            "conocimiento": "knowledge",
            "hermoso": "beautiful",
            "comunicación": "communication"
        }
    },


    "2": {
        "nombre": "Portugués",

        "facil": {
            "casa": "casa",
            "perro": "cachorro",
            "gato": "gato",
            "libro": "livro",
            "agua": "água",
            "escuela": "escola",
            "carro": "carro",
            "comida": "comida"
        },

        "normal": {
            "computadora": "computador",
            "ventana": "janela",
            "amigo": "amigo",
            "mañana": "manhã",
            "familia": "família",
            "profesor": "professor",
            "jardín": "jardim",
            "música": "música"
        },

        "dificil": {
            "medio ambiente": "ambiente",
            "tecnología": "tecnologia",
            "aventura": "aventura",
            "importante": "importante",
            "experiencia": "experiência",
            "conocimiento": "conhecimento",
            "hermoso": "bonito",
            "comunicación": "comunicação"
        }
    },


    "3": {
        "nombre": "Italiano",

        "facil": {
            "casa": "casa",
            "perro": "cane",
            "gato": "gatto",
            "libro": "libro",
            "agua": "acqua",
            "escuela": "scuola",
            "carro": "macchina",
            "comida": "cibo"
        },

        "normal": {
            "computadora": "computer",
            "ventana": "finestra",
            "amigo": "amico",
            "mañana": "mattina",
            "familia": "famiglia",
            "profesor": "insegnante",
            "jardín": "giardino",
            "música": "musica"
        },

        "dificil": {
            "medio ambiente": "ambiente",
            "tecnología": "tecnologia",
            "aventura": "avventura",
            "importante": "importante",
            "experiencia": "esperienza",
            "conocimiento": "conoscenza",
            "hermoso": "bellissimo",
            "comunicación": "comunicazione"
        }
    }
}


# ==========================================
# CONFIGURACIÓN DEL MICRÓFONO
# ==========================================

duration = 4
sample_rate = 44100


# ==========================================
# SELECCIONAR IDIOMA
# ==========================================

def seleccionar_idioma():

    print("\n==============================")
    print("       SELECCIONA IDIOMA")
    print("==============================")

    print("1. Inglés")
    print("2. Portugués")
    print("3. Italiano")

    while True:

        opcion = input("\nSelecciona una opción: ")

        if opcion in palabras:
            return opcion

        print("❌ Opción inválida.")


# ==========================================
# SELECCIONAR DIFICULTAD
# ==========================================

def seleccionar_dificultad():

    print("\n==============================")
    print("       SELECCIONA DIFICULTAD")
    print("==============================")

    print("1. Fácil")
    print("2. Normal")
    print("3. Difícil")

    while True:

        opcion = input("\nSelecciona una opción: ")

        if opcion == "1":
            return "facil"

        elif opcion == "2":
            return "normal"

        elif opcion == "3":
            return "dificil"

        print("❌ Opción inválida.")


# ==========================================
# CONFIGURACIÓN DE DIFICULTAD
# ==========================================

def configuracion_dificultad(dificultad):

    if dificultad == "facil":
        return 5, 10

    elif dificultad == "normal":
        return 10, 20

    elif dificultad == "dificil":
        return 15, 30


# ==========================================
# RECONOCER VOZ
# ==========================================

def reconocer_voz(idioma):

    print("\n🎤 Habla ahora...")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    wav.write("output.wav", sample_rate, recording)

    print("🔎 Reconociendo...")

    recognizer = sr.Recognizer()

    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:

        if idioma == "1":
            codigo_idioma = "en"

        elif idioma == "2":
            codigo_idioma = "pt"

        elif idioma == "3":
            codigo_idioma = "it"

        texto = recognizer.recognize_google(
            audio,
            language=codigo_idioma
        )

        return texto.lower().strip()

    except sr.UnknownValueError:

        print("❌ No se pudo reconocer la respuesta.")
        return ""

    except sr.RequestError:

        print("❌ Error de conexión con el servicio.")
        return ""


# ==========================================
# JUGAR
# ==========================================

def jugar(idioma, dificultad):

    lista = palabras[idioma][dificultad]

    rondas, puntos_por_acierto = configuracion_dificultad(dificultad)

    puntuacion = 0

    palabras_usadas = []

    print("\n================================")
    print("         🎮 COMIENZA EL JUEGO")
    print("================================")

    print("Idioma:", palabras[idioma]["nombre"])
    print("Dificultad:", dificultad)
    print("Rondas:", rondas)

    for ronda in range(1, rondas + 1):

        # Elegir una palabra que no haya aparecido antes
        palabras_disponibles = []

        for palabra in lista:

            if palabra not in palabras_usadas:
                palabras_disponibles.append(palabra)

        palabra_espanol = random.choice(palabras_disponibles)

        palabra_correcta = lista[palabra_espanol]

        palabras_usadas.append(palabra_espanol)

        print("\n--------------------------------")
        print("Ronda", ronda, "de", rondas)
        print("--------------------------------")

        print("\n🇪🇸 Traduce esta palabra:")
        print("👉", palabra_espanol.upper())

        input("\nPresiona ENTER cuando estés listo...")

        respuesta = reconocer_voz(idioma)

        print("\n🗣️ Dijiste:", respuesta)

        # Comparar respuesta
        if respuesta == palabra_correcta.lower():

            puntuacion += puntos_por_acierto

            print("\n✅ ¡CORRECTO!")
            print("+", puntos_por_acierto, "puntos")

        else:

            print("\n❌ INCORRECTO")
            print("La respuesta correcta era:", palabra_correcta)

        print("⭐ Puntuación:", puntuacion)


    # ======================================
    # RESULTADO FINAL
    # ======================================

    print("\n================================")
    print("          🏁 FIN DEL JUEGO")
    print("================================")

    puntuacion_maxima = rondas * puntos_por_acierto

    print("\n🌎 Idioma:", palabras[idioma]["nombre"])
    print("⭐ Puntuación final:", puntuacion)
    print("🏆 Puntuación máxima:", puntuacion_maxima)

    if puntuacion == puntuacion_maxima:

        print("\n🏆 ¡PERFECTO!")

    elif puntuacion >= puntuacion_maxima * 0.7:

        print("\n👏 ¡Muy buen trabajo!")

    elif puntuacion >= puntuacion_maxima * 0.4:

        print("\n👍 Buen trabajo, pero puedes mejorar.")

    else:

        print("\n📚 Sigue practicando.")


# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================

def main():

    print("\n======================================")
    print("       🌎 LANGUAGE SPEAKING GAME")
    print("======================================")

    while True:

        idioma = seleccionar_idioma()

        print("\nHas seleccionado:", palabras[idioma]["nombre"])

        dificultad = seleccionar_dificultad()

        jugar(idioma, dificultad)

        print("\n================================")
        print("¿Quieres jugar nuevamente?")
        print("1. Sí")
        print("2. No")
        print("================================")

        opcion = input("\nSelecciona: ")

        if opcion != "1":

            print("\n👋 Gracias por jugar.")
            break


# ==========================================
# INICIAR PROGRAMA
# ==========================================

main()

