'''
Flask app to demonstrate emotion detection using Watson
'''
from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask('Emotion Detector')

@app.route("/emotionDetector")
def sent_detector():
    ''' Executing this function initiates the application of emotion
    detection to be executed over the Flask channel and deployed on
    localhost:5000.
    '''
    # Retrieve the text to analyze from the request arguments
    text_to_analyze = request.args.get('textToAnalyze')
    # Pass the text to the emotion_detector function and store the response
    emotions = emotion_detector(text_to_analyze)
    # Check if the emotions are None, indicating an error or invalid input
    if emotions is None:
        return "Invalid input! Try again."
    if all(value is None for value in emotions.values()):
        dominant_emotion = None
    else:
        dominant_emotion = max(emotions, key=emotions.get)
    if dominant_emotion is None:
        return "Invalid text! Please try again!"
    # Values for the detected emotions
    anger = emotions['anger']
    disgust = emotions['disgust']
    fear = emotions['fear']
    joy = emotions['joy']
    sadness = emotions['sadness']
    comment = (
        f"For the given statement, the system response is "
        f"'anger': {anger}, 'disgust': {disgust}, "
        f"'fear': {fear}, 'joy': {joy} and 'sadness': {sadness}. "
        f"The dominant emotion is {dominant_emotion}."
    )
    return comment

@app.route("/")
def render_index_page():
    '''
    Route to deliver the index-page
    '''
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
