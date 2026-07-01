"""
Configuration settings for Music Recommendation System
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Emotion classes
EMOTIONS = [
    'angry', 
    'disgust', 
    'fear', 
    'happy', 
    'sad', 
    'surprise', 
    'neutral'
]

# Emotion to music mapping
EMOTION_MUSIC_MAPPING = {
    'happy': {
        'keywords': ['happy upbeat music', 'feel good songs', 'party music', 'cheerful pop'],
        'playlist_name': 'Happy Vibes'
    },
    'sad': {
        'keywords': ['sad emotional songs', 'heartbreak songs', 'melancholy music', 'sad ballads'],
        'playlist_name': 'Sad Melodies'
    },
    'angry': {
        'keywords': ['angry rock music', 'aggressive rap', 'intense music', 'rage songs'],
        'playlist_name': 'Anger Release'
    },
    'neutral': {
        'keywords': ['chill lofi music', 'relaxing instrumental', 'calm background music', 'study music'],
        'playlist_name': 'Chill Mode'
    },
    'fear': {
        'keywords': ['calming soothing music', 'anxiety relief music', 'peaceful meditation', 'relaxing sounds'],
        'playlist_name': 'Calm & Peaceful'
    },
    'surprise': {
        'keywords': ['exciting epic music', 'energetic songs', 'adventure music', 'uplifting pop'],
        'playlist_name': 'Excitement Mode'
    },
    'disgust': {
        'keywords': ['cool alternative rock', 'edgy music', 'indie rock songs', 'alternative music'],
        'playlist_name': 'Alternative Vibes'
    }
}

# Camera settings
CAMERA_CONFIG = {
    'frame_width': 640,
    'frame_height': 480,
    'fps': 30,
    'emotion_sample_count': 30,  # Number of frames to sample for emotion detection
    'confidence_threshold': 0.5
}

# Model settings
MODEL_CONFIG = {
    'model_path': 'models/fer2013_mini_XCEPTION.hdf5',
    'image_size': 48,
    'classifier_path': 'models/face_detect.xml'
}

# YouTube API
YOUTUBE_CONFIG = {
    'api_key': os.getenv('YOUTUBE_API_KEY', ''),
    'max_results': 10
}

# DeepFace settings
DEEPFACE_CONFIG = {
    'model_name': 'Facenet',
    'detector_backend': 'retinaface',
    'distance_metric': 'cosine'
}