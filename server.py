"""
Emotion Detection Flask Web Application Server
"""
from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")

@app.route("/")
def render_index_page():
    """
    Renders the main index page (index.html).
    """
    return render_template("index.html")

@app.route("/emotionDetector")
def sent_analyzer():
    """
    Analyzes text received from web client and returns formatted emotion scores.
    Handles invalid/blank text inputs gracefully.
    """
    # Retrieve text parameter from query string
    text_to_analyze = request.args.get('textToAnalyze')

    # Analyze emotions using EmotionDetection module
    response = emotion_detector(text_to_analyze)

    # Check if the dominant_emotion is None (indicates invalid/blank input)
    if response['dominant_emotion'] is None:
        return "Invalid text! Please try again!"

    # Format output string expected by frontend JS
    return (
        f"For the given statement, the system response is 'anger': {response['anger']}, "
        f"'disgust': {response['disgust']}, 'fear': {response['fear']}, "
        f"'joy': {response['joy']} and 'sadness': {response['sadness']}. "
        f"The dominant emotion is {response['dominant_emotion']}."
    )



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
