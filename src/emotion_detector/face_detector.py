"""
Face Detector using OpenCV
"""
import cv2
import numpy as np
from config.config import MODEL_CONFIG


class FaceDetector:
    """
    Class for face detection using OpenCV Haar Cascades
    """
    
    def __init__(self):
        """Initialize face detector with Haar cascade"""
        # Load pre-trained face detector
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        
        # Load eye cascade for better detection
        self.eye_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_eye.xml'
        )
        
        print("✓ Face Detector initialized successfully")
    
    def detect_faces(self, frame):
        """
        Detect faces in a frame
        
        Args:
            frame: OpenCV video frame (BGR format)
            
        Returns:
            list: List of face rectangles (x, y, w, h)
        """
        # Convert to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30),
            flags=cv2.CASCADE_SCALE_IMAGE
        )
        
        return faces
    
    def crop_face(self, frame, face_rect):
        """
        Crop face region from frame
        
        Args:
            frame: OpenCV video frame
            face_rect: Face rectangle (x, y, w, h)
            
        Returns:
            ndarray: Cropped face region
        """
        x, y, w, h = face_rect
        face_crop = frame[y:y+h, x:x+w]
        return face_crop
    
    def draw_face_boxes(self, frame, faces):
        """
        Draw rectangles around detected faces
        
        Args:
            frame: OpenCV video frame
            faces: List of face rectangles
            
        Returns:
            ndarray: Frame with drawn boxes
        """
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        
        return frame


# Import cv2
import cv2