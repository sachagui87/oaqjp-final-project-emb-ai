"""Servidor web que detecta emociones en un texto."""


from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

app = Flask("Emotion Detector")

@app.route("/emotionDetector")
def detectar():
    """Recibe un texto y devuelve sus emociones y la dominante."""
    texto = request.args.get("textToAnalyze")
    r = emotion_detector(texto)
    if r["dominant_emotion"] is None:
        return "Invalid text! Please try again!"
    return (
        f"For the given statement, the system response is "
        f"'anger': {r['anger']}, 'disgust': {r['disgust']}, "
        f"'fear': {r['fear']}, 'joy': {r['joy']} and "
        f"'sadness': {r['sadness']}. "
        f"The dominant emotion is <b>{r['dominant_emotion']}</b>."    )


@app.route("/")
def inicio():
    """Muestra la página principal de la aplicación."""
    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
