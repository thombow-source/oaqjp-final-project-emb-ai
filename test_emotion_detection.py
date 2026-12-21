from EmotionDetection.emotion_detection import emotion_detector
import unittest

class TestEmotionDetector(unittest.TestCase):
    def test_emotion_detector(self):
        # Test case for dominant Emotion 'joy'
        result_1 = emotion_detector('I am glad this happened')

        self.assertEqual(result_1['label'], 'SENT_POSITIVE')

        # Test case for dominant emotion 'anger'
        result_2 = emotion_detector('I am really mad about this')

        self.assertEqual(result_2['label'], 'SENT_NEGATIVE')
        
        # Test case for dominant Emotion 'disgust'
        result_3 = emotion_detector('I feel disgusted just hearing about this')
        
        self.assertEqual(result_3['label'], 'SENT_NEUTRAL')
        
         # Test case for dominant Emotion 'sadness'
        result_4 = emotion_detector('I am so sad about this')
       
        self.assertEqual(result_3['label'], 'SENT_NEUTRAL') 
       
        # Test case for dominant Emotion 'fear'
        result_5 = emotion_detector('I am really afraid that this will happen')
       
        self.assertEqual(result_3['label'], 'SENT_NEUTRAL')

unittest.main()