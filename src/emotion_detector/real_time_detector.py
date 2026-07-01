"""
Real-time Emotion Detection from Webcam
"""
import cv2
import numpy as np
from collections import Counter
from tqdm import tqdm
from .face_detector import FaceDetector
from .emotion_model import EmotionModel
from config.config import EMOTIONS, CAMERA_CONFIG


class RealTimeEmotionDetector:
    """
    Real-time emotion detection from webcam feed
    """
    
    def __init__(self):
        """Initialize real-time detector"""
        self.face_detector = FaceDetector()
        self.emotion_model = EmotionModel()
        self.cap = None
        print("✓ Real-time Emotion Detector initialized")
    
    def start_camera(self):
        """Start webcam capture"""
        self.cap = cv2.VideoCapture(0)
        
        # Set camera properties
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAMERA_CONFIG['frame_width'])
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAMERA_CONFIG['frame_height'])
        self.cap.set(cv2.CAP_PROP_FPS, CAMERA_CONFIG['fps'])
        
        if not self.cap.isOpened():
            raise RuntimeError("Cannot open webcam")
        
        print("✓ Camera started")
    
    def stop_camera(self):
        """Stop webcam capture"""
        if self.cap:
            self.cap.release()
            print("✓ Camera stopped")
    
    def detect_emotion_realtime(self, num_samples=None):
        """
        Detect emotion from real-time webcam feed
        
        Args:
            num_samples: Number of frames to sample (default: 30)
            
        Returns:
            tuple: (dominant_emotion, confidence, all_predictions)
        """
        if num_samples is None:
            num_samples = CAMERA_CONFIG['emotion_sample_count']
        
        self.start_camera()
        emotions_detected = []
        
        print(f"\n📹 Capturing {num_samples} frames for emotion detection...")
        print("Make sure your face is clearly visible\n")
        
        try:
            frame_count = 0
            
            # Progress bar for sampling
            with tqdm(total=num_samples, desc="Sampling frames") as pbar:
                while frame_count < num_samples:
                    ret, frame = self.cap.read()
                    
                    if not ret:
                        print("Failed to capture frame")
                        break
                    
                    # Detect faces
                    faces = self.face_detector.detect_faces(frame)
                    
                    if len(faces) > 0:
                        # Take the largest face
                        face = max(faces, key=lambda f: f[2] * f[3])
                        x, y, w, h = face
                        
                        # Draw face box
                        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                        
                        # Crop and detect emotion
                        face_crop = self.face_detector.crop_face(frame, face)
                        
                        # Use DeepFace for emotion detection
                        emotion_result = self.emotion_model.detect_emotion(frame=face_crop)
                        
                        if emotion_result:
                            dominant_emotion, confidence = self.emotion_model.get_dominant_emotion(emotion_result)
                            
                            if dominant_emotion:
                                emotions_detected.append(dominant_emotion)
                                
                                # Display emotion on frame
                                cv2.putText(frame, f"{dominant_emotion}: {confidence:.2f}", 
                                          (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, 
                                          (0, 255, 0), 2)
                        
                        frame_count += 1
                        pbar.update(1)
                    
                    # Display frame
                    cv2.putText(frame, "Detecting emotion... Press 'q' to quit", 
                              (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
                    cv2.imshow('Emotion Detection', frame)
                    
                    # Press 'q' to quit early
                    if cv2.waitKey(1) & 0xFF == ord('q'):
                        break
            
            # Analyze results
            if emotions_detected:
                emotion_counter = Counter(emotions_detected)
                dominant_emotion = emotion_counter.most_common(1)[0][0]
                frequency = emotion_counter[dominant_emotion] / len(emotions_detected)
                
                print(f"\n✓ Emotion detection complete!")
                print(f"  Dominant Emotion: {dominant_emotion.upper()}")
                print(f"  Confidence: {frequency:.2%} ({emotion_counter[dominant_emotion]}/{len(emotions_detected)} frames)")
                print(f"\n  All emotions detected:")
                for emotion, count in emotion_counter.most_common():
                    print(f"    - {emotion}: {count} times")
                
                return dominant_emotion, frequency, emotions_detected
            else:
                print("✗ No emotion detected")
                return None, 0, []
                
        finally:
            self.stop_camera()
            cv2.destroyAllWindows()
    
    def stream_emotion(self):
        """
        Continuous emotion detection stream
        Press 'q' to quit, 's' to capture emotion
        """
        self.start_camera()
        current_emotion = "Unknown"
        current_confidence = 0
        
        print("\n📹 Starting real-time emotion stream...")
        print("Press 's' to sample emotion, 'q' to quit\n")
        
        try:
            while True:
                ret, frame = self.cap.read()
                
                if not ret:
                    break
                
                # Detect faces
                faces = self.face_detector.detect_faces(frame)
                
                if len(faces) > 0:
                    face = max(faces, key=lambda f: f[2] * f[3])
                    x, y, w, h = face
                    
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                    
                    face_crop = self.face_detector.crop_face(frame, face)
                    emotion_result = self.emotion_model.detect_emotion(frame=face_crop)
                    
                    if emotion_result:
                        dominant_emotion, confidence = self.emotion_model.get_dominant_emotion(emotion_result)
                        
                        if dominant_emotion:
                            current_emotion = dominant_emotion
                            current_confidence = confidence
                            
                            cv2.putText(frame, f"{dominant_emotion}", 
                                      (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, 
                                      (0, 255, 0), 2)
                
                # Display current emotion
                cv2.putText(frame, f"Current: {current_emotion}", 
                          (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
                cv2.putText(frame, f"Confidence: {current_confidence:.2f}", 
                          (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
                cv2.putText(frame, "Press 's' to sample, 'q' to quit", 
                          (10, 500), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
                
                cv2.imshow('Emotion Stream', frame)
                
                key = cv2.waitKey(1) & 0xFF
                
                if key == ord('q'):
                    break
                elif key == ord('s'):
                    print(f"\n🎯 Captured emotion: {current_emotion}")
        
        finally:
            self.stop_camera()
            cv2.destroyAllWindows()


# Import cv2
import cv2