import unittest
from unittest.mock import patch
from EmotionDetection.emotion_detection import emotion_detector

class TestEmotionDetection(unittest.TestCase):
    """
    Unit tests for the Emotion Detection application.
    """

    @patch('EmotionDetection.emotion_detection.requests.post')
    def test_joy_emotion(self, mock_post):
        # Mock Watson API response for joy
        mock_post.return_value.text = '{"emotionPredictions": [{"emotion": {"anger": 0.01, "disgust": 0.01, "fear": 0.01, "joy": 0.95, "sadness": 0.02}}]}'
        result = emotion_detector("I am glad this happened")
        self.assertEqual(result['dominant_emotion'], 'joy')

    @patch('EmotionDetection.emotion_detection.requests.post')
    def test_anger_emotion(self, mock_post):
        # Mock Watson API response for anger
        mock_post.return_value.text = '{"emotionPredictions": [{"emotion": {"anger": 0.92, "disgust": 0.03, "fear": 0.02, "joy": 0.01, "sadness": 0.02}}]}'
        result = emotion_detector("I am really mad about this")
        self.assertEqual(result['dominant_emotion'], 'anger')

    @patch('EmotionDetection.emotion_detection.requests.post')
    def test_disgust_emotion(self, mock_post):
        # Mock Watson API response for disgust
        mock_post.return_value.text = '{"emotionPredictions": [{"emotion": {"anger": 0.05, "disgust": 0.88, "fear": 0.03, "joy": 0.01, "sadness": 0.03}}]}'
        result = emotion_detector("I feel disgusted just thinking about this")
        self.assertEqual(result['dominant_emotion'], 'disgust')

    @patch('EmotionDetection.emotion_detection.requests.post')
    def test_sadness_emotion(self, mock_post):
        # Mock Watson API response for sadness
        mock_post.return_value.text = '{"emotionPredictions": [{"emotion": {"anger": 0.02, "disgust": 0.02, "fear": 0.02, "joy": 0.01, "sadness": 0.93}}]}'
        result = emotion_detector("I am so sad about this")
        self.assertEqual(result['dominant_emotion'], 'sadness')

    @patch('EmotionDetection.emotion_detection.requests.post')
    def test_fear_emotion(self, mock_post):
        # Mock Watson API response for fear
        mock_post.return_value.text = '{"emotionPredictions": [{"emotion": {"anger": 0.02, "disgust": 0.02, "fear": 0.91, "joy": 0.01, "sadness": 0.04}}]}'
        mock_post.return_value.status_code = 200
        result = emotion_detector("I am so fearful of this")
        self.assertEqual(result['dominant_emotion'], 'fear')

    def test_empty_input(self):
        # Test blank / empty text input
        result = emotion_detector("")
        self.assertIsNone(result['dominant_emotion'])
        self.assertIsNone(result['anger'])

    @patch('EmotionDetection.emotion_detection.requests.post')
    def test_invalid_input_status_400(self, mock_post):
        # Mock Watson API 400 Bad Request error
        mock_post.return_value.status_code = 400
        result = emotion_detector("   ")
        self.assertIsNone(result['dominant_emotion'])

if __name__ == '__main__':
    unittest.main()

