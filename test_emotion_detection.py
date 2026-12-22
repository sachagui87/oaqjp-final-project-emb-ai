import unittest
from EmotionDetection import emotion_detector

class TestEmotionDetector(unittest.TestCase):
    def test_joy(self):
        resultado = emotion_detector("I am glad this happened")
        self.assertEqual(resultado["dominant_emotion"], "joy")

    def test_anger(self):
        resultado = emotion_detector("I am really mad about this")
        self.assertEqual(resultado["dominant_emotion"], "anger")

    def test_disgust(self):
        resultado = emotion_detector("I feel disgusted just hearing about this")
        self.assertEqual(resultado["dominant_emotion"], "disgust")

    def test_sadness(self):
        resultado = emotion_detector("I am so sad about this")
        self.assertEqual(resultado["dominant_emotion"], "sadness")

    def test_fear(self):
        resultado = emotion_detector("I am really afraid that this will happen")
        self.assertEqual(resultado["dominant_emotion"], "fear")

if __name__ == "__main__":
    unittest.main()
