"""
Facial Emotion Detection Module using FER library.
"""
import cv2
import numpy as np
from fer import FER
from typing import Dict, Optional, Tuple
import base64


class EmotionDetector:
    """Class for detecting emotions from facial expressions using FER."""
    
    def __init__(self):
        """Initialize the FER emotion detector."""
        self.detector = FER(mtcnn=True)  # Use MTCNN for better accuracy
    
    def detect_emotion_from_frame(self, frame: np.ndarray) -> Dict[str, any]:
        """
        Detect emotion from a video frame.
        
        Args:
            frame: OpenCV frame (numpy array)
        
        Returns:
            Dictionary with emotion, confidence, and bounding box info
        """
        try:
            # FER expects RGB, OpenCV uses BGR
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Detect emotions
            emotions = self.detector.detect_emotions(rgb_frame)
            
            if not emotions:
                return {
                    'emotion': None,
                    'confidence': 0.0,
                    'all_emotions': {},
                    'face_detected': False
                }
            
            # Get the first detected face (usually the main subject)
            face_data = emotions[0]
            emotions_dict = face_data['emotions']
            
            # Get the dominant emotion
            dominant_emotion = max(emotions_dict, key=emotions_dict.get)
            confidence = emotions_dict[dominant_emotion]
            
            return {
                'emotion': dominant_emotion,
                'confidence': float(confidence),
                'all_emotions': emotions_dict,
                'face_detected': True,
                'bounding_box': face_data.get('box', {})
            }
        
        except Exception as e:
            print(f"Error detecting emotion: {str(e)}")
            return {
                'emotion': None,
                'confidence': 0.0,
                'all_emotions': {},
                'face_detected': False,
                'error': str(e)
            }
    
    def detect_emotion_from_base64(self, base64_string: str) -> Dict[str, any]:
        """
        Detect emotion from a base64-encoded image.
        
        Args:
            base64_string: Base64-encoded image string (with or without data URL prefix)
        
        Returns:
            Dictionary with emotion, confidence, and bounding box info
        """
        try:
            # Remove data URL prefix if present
            if ',' in base64_string:
                base64_string = base64_string.split(',')[1]
            
            # Decode base64 to image
            image_data = base64.b64decode(base64_string)
            nparr = np.frombuffer(image_data, np.uint8)
            frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            if frame is None:
                return {
                    'emotion': None,
                    'confidence': 0.0,
                    'all_emotions': {},
                    'face_detected': False,
                    'error': 'Failed to decode image'
                }
            
            return self.detect_emotion_from_frame(frame)
        
        except Exception as e:
            print(f"Error processing base64 image: {str(e)}")
            return {
                'emotion': None,
                'confidence': 0.0,
                'all_emotions': {},
                'face_detected': False,
                'error': str(e)
            }
    
    def get_emotion_summary(self, detection_result: Dict[str, any]) -> str:
        """
        Get a human-readable summary of the detection result.
        
        Args:
            detection_result: Result from detect_emotion_from_frame or detect_emotion_from_base64
        
        Returns:
            Summary string
        """
        if not detection_result.get('face_detected', False):
            return "No face detected. Please ensure your face is visible in the camera."
        
        emotion = detection_result.get('emotion', 'Unknown')
        confidence = detection_result.get('confidence', 0.0)
        
        return f"Detected: {emotion.capitalize()} (Confidence: {confidence:.2%})"
