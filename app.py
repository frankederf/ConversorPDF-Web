from flask import Flask, render_template, request, send_file
import PyPDF2
from gtts import gTTS
import os

app = Flask(__name__)

# Carpeta para guardar archivos temporales
DOWNLOAD_FOLDER = "downloads"
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

# --- Función para extraer texto del PDF ---
def leer_pdf(pdf_file):
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    texto = ""
    for page in pdf_reader.pages:
        texto += page.extract_text() + "\n"
    return texto

@app.route("/", methods=["GET", "POST"])
def index():
    texto = ""

    if request.method == "POST":
        archivo = request.files["pdf"]

        if archivo and archivo.filename.endswith(".pdf"):
            # Extraer texto
            texto = leer_pdf(archivo)

            if "texto" in request.form:
                # Guardar como TXT
                txt_path = os.path.join(DOWNLOAD_FOLDER, "salida.txt")
                with open(txt_path, "w", encoding="utf-8") as f:
                    f.write(texto)
                return send_file(txt_path, as_attachment=True)

            elif "audio" in request.form:
                # Convertir a audio con gTTS
                audio_path = os.path.join(DOWNLOAD_FOLDER, "salida.mp3")
                tts = gTTS(texto, lang="es")
                tts.save(audio_path)
                return send_file(audio_path, as_attachment=True)

    return render_template("index.html", texto=texto)

if __name__ == "__main__":
    app.run(debug=True)
