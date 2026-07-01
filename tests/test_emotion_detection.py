"""
Tests for Emotion Detection Module
"""
import unittest
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.emotion_detector.emotion_model import EmotionModel
from src.emotion_detector.face_detector import FaceDetector
from src.music_recommender.music_database import MusicDatabase


class TestEmotionModel(unittest.TestCase):
    """Test cases for EmotionModel"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.model = EmotionModel()
    
    def test_model_initialization(self):
        """Test that model initializes correctly"""
        self.assertIsNotNone(self.model)
        self.assertEqual(self.model.model_name, 'FER')
    
    def test_emotion_classes(self):
        """Test that emotion class has correct structure"""
        expected_emotions = ['angry', 'disgust', 'fear', 'happy', 'sad', 'surprise', 'neutral']
        # This would be tested with actual image data
        self.assertTrue(hasattr(self.model, 'detect_emotion'))


class TestFaceDetector(unittest.TestCase):
    """Test cases for FaceDetector"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.detector = FaceDetector()
    
    def test_detector_initialization(self):
        """Test that detector initializes correctly"""
        self.assertIsNotNone(self.detector)
        self.assertIsNotNone(self.detector.face_cascade)


class TestMusicDatabase(unittest.TestCase):
    """Test cases for MusicDatabase"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.db = MusicDatabase()
    
    def test_database_loaded(self):
        """Test that database loads correctly"""
        self.assertIsNotNone(self.db.df)
    
    def test_get_emotions(self):
        """Test getting songs by emotion"""
        songs = self.db.get_songs_by_emotion('happy', top_n=5)
        self.assertIsInstance(songs, list)
        self.assertLessEqual(len(songs), 5)
    
    def test_get_all_emotions(self):
        """Test getting all emotion categories"""
        emotions = self.db.get_all_emotions()
        self.assertIsInstance(emotions, list)
        self.assertGreater(len(emotions), 0)


if __name__ == '__main__':
    unittest.main()