from EmotionDetection.emotion_detection import emotion_detector
import unittest

class TestEmotionDetector(unittest.TestCase):
    def test_emotion_detector(self):
        # Test case for dominant Emotion 'joy'
        dominant_emotion_1 = emotion_detector('I am glad this happened')
        self.assertEqual(max(dominant_emotion_1, key=dominant_emotion_1.get), 'joy')
        
        # Test case for dominant emotion 'anger'
        dominant_emotion_2 = emotion_detector('I am really mad about this')
        self.assertEqual(max(dominant_emotion_2, key=dominant_emotion_2.get), 'anger')
        
        # Test case for dominant Emotion 'disgust'
        dominant_emotion_3 = emotion_detector('I feel disgusted just hearing about this')
        self.assertEqual(max(dominant_emotion_3, key=dominant_emotion_3.get), 'disgust')
        
        # Test case for dominant Emotion 'sadness'
        dominant_emotion_4 = emotion_detector('I am so sad about this')
        self.assertEqual(max(dominant_emotion_4, key=dominant_emotion_4.get), 'sadness') 

        # Test case for dominant Emotion 'fear'
        dominant_emotion_5 = emotion_detector('I am really afraid that this will happen')
        self.assertEqual(max(dominant_emotion_5, key=dominant_emotion_5.get), 'fear')


unittest.main()