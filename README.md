:

📘 Conversor de PDF a Texto o Audio (Web)

Una aplicación web en Python con Flask que convierte archivos PDF en texto o en audio (voz sintética).
Ideal para personas con discapacidad visual o para quienes prefieren escuchar en lugar de leer. 🎧

La interfaz es interactiva y responsive, compatible con escritorio y móviles.

🚀 Características

. Subida de archivos PDF desde la web.

. Guardar contenido como archivo .txt.

. Convertir PDF a audio (.mp3) usando pyttsx3.

. Interfaz web moderna y responsiva.

. Footer con derechos de autor.

🛠️ Tecnologías usadas

Python 3

Flask
 → Framework web

PyPDF2
 → Para leer PDFs

gTTS
 → Para convertir texto en voz (usa Google Text-to-Speech)

HTML / CSS / JavaScript → Interfaz y funcionalidad web

📂 Estructura del proyecto
ConversorPDF-Web/
├── app.py             # Código principal de Flask
├── requirements.txt   # Librerías necesarias
├── README.md          # Documentación del proyecto
├── static/
│   └── style.css      # Estilos CSS
└── templates/
    └── index.html     # Página web principal

▶️ Cómo usarlo localmente
1. Clona este repositorio o descarga los archivos.
git clone https://github.com/frankederf/ConversorPDF-Web.git
cd ConversorPDF-Web

2. Instala las dependencias:
pip install -r requirements.txt

3. Ejecuta la aplicación:
python app.py

4. Abre tu navegador y visita:
http://127.0.0.1:5000/

5. En Start Command escribe:
python app.py

3️⃣ Agregar el link al README
🌐 **Prueba la app en línea:** [Conversor PDF Web](https://conversorpdf-web.onrender.com)

📱 Responsive

La página se adapta a móviles, tablets y escritorio.

Contenedor central flexible y botones grandes para fácil uso en cualquier pantalla.

👨‍💻 Autor

Desarrollado por Frank Flores.
© 2025 Frank Flores. Todos los derechos reservados.
