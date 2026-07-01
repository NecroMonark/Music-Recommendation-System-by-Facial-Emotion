"""
Utility helper functions
"""
import cv2
import numpy as np
from datetime import datetime


def save_screenshot(frame, filename=None):
    """
    Save a screenshot from frame
    
    Args:
        frame: OpenCV frame
        filename: Output filename (optional)
    """
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"
    
    cv2.imwrite(filename, frame)
    print(f"✓ Screenshot saved: {filename}")
    return filename


def draw_emotion_text(frame, emotion, confidence, position=(10, 50)):
    """
    Draw emotion text on frame
    
    Args:
        frame: OpenCV frame
        emotion: Emotion string
        confidence: Confidence value (0-1)
        position: Text position (x, y)
        
    Returns:
        ndarray: Frame with drawn text
    """
    # Color coding for emotions
    emotion_colors = {
        'happy': (0, 255, 0),
        'sad': (0, 0, 255),
        'angry': (0, 100, 255),
        'neutral': (255, 255, 0),
        'fear': (255, 0, 255),
        'surprise': (0, 255, 255),
        'disgust': (100, 0, 255)
    }
    
    color = emotion_colors.get(emotion.lower(), (255, 255, 255))
    
    # Draw text
    cv2.putText(frame, f"Emotion: {emotion.title()}", position, 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
    cv2.putText(frame, f"Confidence: {confidence:.2f}", (position[0], position[1] + 30), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
    
    return frame


def create_emotion_summary(emotions_list):
    """
    Create a summary of detected emotions
    
    Args:
        emotions_list: List of detected emotions
        
    Returns:
        dict: Emotion summary statistics
    """
    from collections import Counter
    
    if not emotions_list:
        return {'error': 'No emotions provided'}
    
    counter = Counter(emotions_list)
    total = len(emotions_list)
    
    summary = {
        'total_samples': total,
        'unique_emotions': len(counter),
        'distribution': {},
        'dominant': None,
        'dominant_percentage': 0
    }
    
    for emotion, count in counter.most_common():
        percentage = (count / total) * 100
        summary['distribution'][emotion] = {
            'count': count,
            'percentage': percentage
        }
        
        if summary['dominant'] is None:
            summary['dominant'] = emotion
            summary['dominant_percentage'] = percentage
    
    return summary


def format_time(seconds):
    """
    Format seconds into MM:SS format
    
    Args:
        seconds: Time in seconds
        
    Returns:
        str: Formatted time string
    """
    minutes = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{minutes:02d}:{secs:02d}"


def get_emotion_color(emotion):
    """
    Get color code for an emotion
    
    Args:
        emotion: Emotion string
        
    Returns:
        tuple: RGB color tuple
    """
    emotion_colors = {
        'happy': (0, 255, 0),
        'sad': (0, 0, 255),
        'angry': (0, 100, 255),
        'neutral': (255, 255, 0),
        'fear': (255, 0, 255),
        'surprise': (0, 255, 255),
        'disgust': (100, 0, 255)
    }
    
    return emotion_colors.get(emotion.lower(), (255, 255, 255))