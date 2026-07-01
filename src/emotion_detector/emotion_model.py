"""
Emotion Model using DeepFace for facial emotion recognition
"""
import numpy as np
from deepface import DeepFace
from config.config import EMOTIONS, MODEL_CONFIG


class EmotionModel:
    """
    Class for emotion detection using pre-trained DeepFace models
    """
    
    def __init__(self):
        """Initialize the emotion model"""
        self.model_name = 'FER'  # Built-in emotion model in DeepFace
        self.detector_backend = 'retinaface'
        print("✓ Emotion Model initialized successfully")
    
    def detect_emotion(self, image_path=None, frame=None):
        """
        Detect emotion from image or video frame
        
        Args:
            image_path: Path to image file (optional)
            frame: OpenCV video frame (optional)
            
        Returns:
            dict: Emotion prediction with confidence scores
        """
        try:
            if frame is not None:
                # Convert BGR to RGB for DeepFace
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                result = DeepFace.analyze(
                    img_path=frame_rgb,
                    actions=['emotion'],
                    detector_backend=self.detector_backend,
                    enforce_detection=False,
                    silent=True
                )
            elif image_path is not None:
                result = DeepFace.analyze(
                    img_path=image_path,
                    actions=['emotion'],
                    detector_backend=self.detector_backend,
                    enforce_detection=False,
                    silent=True
                )
            else:
                raise ValueError("Either image_path or frame must be provided")
            
            # Handle case where result might be a list
            if isinstance(result, list):
                result = result[0]
            
            return result
            
        except Exception as e:
            print(f"Error in emotion detection: {str(e)}")
            return None
    
    def get_dominant_emotion(self, emotion_result):
        """
        Extract dominant emotion from detection result
        
        Args:
            emotion_result: Result from detect_emotion()
            
        Returns:
            tuple: (dominant_emotion, confidence)
        """
        if emotion_result is None:
            return None, 0
        
        try:
            dominant_emotion = emotion_result['dominant_emotion']
            emotion_dict = emotion_result['emotion']
            confidence = emotion_dict.get(dominant_emotion, 0)
            
            return dominant_emotion, confidence
        except Exception as e:
            print(f"Error extracting dominant emotion: {str(e)}")
            return None, 0


# Import cv2 at module level
import cv2