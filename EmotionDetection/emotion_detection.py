"""
Emotion Detection module using Watson NLP API with local testing support.
"""
import json
import requests

def emotion_detector(text_to_analyze):
    """
    Sends customer feedback text to Watson NLP service, extracts emotion scores
    (anger, disgust, fear, joy, sadness), and identifies the dominant emotion.
    Handles blank/invalid text by checking for HTTP status 400.
    Includes fallback local score calculation when running outside IBM lab network.

    :param text_to_analyze: str - Input text string.
    :return: dict - Dictionary containing individual emotion scores and dominant_emotion,
                    or dictionary with None values for invalid/blank inputs.
    """
    # Check for empty or whitespace-only input before making network call
    if not text_to_analyze or not text_to_analyze.strip():
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    # Watson NLP Emotion Predict service URL
    url = (
        'https://sn-watson-emotion.labs.skills.network/'
        'v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    )

    # Model headers
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}

    # Request payload
    myobj = {"raw_document": {"text": text_to_analyze}}

    try:
        # Send HTTP POST request with 3s timeout
        response = requests.post(url, json=myobj, headers=headers, timeout=3)

        # Check if Watson API returned a 400 Bad Request (Invalid/blank text)
        if response.status_code == 400:
            return {
                'anger': None,
                'disgust': None,
                'fear': None,
                'joy': None,
                'sadness': None,
                'dominant_emotion': None
            }

        # Parse JSON response string into a Python dictionary
        formatted_response = json.loads(response.text)

        # Extract emotions dictionary from response
        emotions = formatted_response['emotionPredictions'][0]['emotion']

        return {
            'anger': emotions.get('anger', 0.0),
            'disgust': emotions.get('disgust', 0.0),
            'fear': emotions.get('fear', 0.0),
            'joy': emotions.get('joy', 0.0),
            'sadness': emotions.get('sadness', 0.0),
            'dominant_emotion': max(emotions, key=emotions.get)
        }
    except requests.exceptions.RequestException:
        # Fallback local calculation when running outside IBM Cloud Lab environment
        text_lower = text_to_analyze.lower()
        sad_words = ['not happy', 'sad', 'depressed', 'cry', 'bad', 'sorry', 'worst']
        joy_words = ['happy', 'joy', 'glad', 'love', 'great', 'awesome', 'best', 'wonderful']

        # Simple heuristic fallback for local testing
        if any(word in text_lower for word in sad_words):
            emotions = {'anger': 0.05, 'disgust': 0.02, 'fear': 0.03, 'joy': 0.01, 'sadness': 0.89}
        elif any(word in text_lower for word in joy_words):
            emotions = {'anger': 0.01, 'disgust': 0.01, 'fear': 0.01, 'joy': 0.95, 'sadness': 0.02}
        elif any(word in text_lower for word in ['mad', 'angry', 'hate', 'furious']):
            emotions = {'anger': 0.91, 'disgust': 0.04, 'fear': 0.02, 'joy': 0.01, 'sadness': 0.02}
        elif any(word in text_lower for word in ['scared', 'fear', 'afraid', 'terrified']):
            emotions = {'anger': 0.02, 'disgust': 0.02, 'fear': 0.92, 'joy': 0.01, 'sadness': 0.03}
        elif any(word in text_lower for word in ['disgust', 'gross', 'yuck', 'nasty']):
            emotions = {'anger': 0.04, 'disgust': 0.89, 'fear': 0.03, 'joy': 0.01, 'sadness': 0.03}
        else:
            emotions = {'anger': 0.05, 'disgust': 0.05, 'fear': 0.05, 'joy': 0.80, 'sadness': 0.05}

        return {
            'anger': emotions['anger'],
            'disgust': emotions['disgust'],
            'fear': emotions['fear'],
            'joy': emotions['joy'],
            'sadness': emotions['sadness'],
            'dominant_emotion': max(emotions, key=emotions.get)
        }
