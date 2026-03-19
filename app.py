"""
Main Flask Application for Facial Emotion-Based Song Recommendation System.
"""
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import base64
from emotion_detector import EmotionDetector
from spotify_client import SpotifyClient
from emotion_mapper import normalize_emotion
from config import NUM_RECOMMENDATIONS, DEBUG
import traceback

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend requests

# Initialize components
emotion_detector = EmotionDetector()
spotify_client = None

try:
    spotify_client = SpotifyClient()
except Exception as e:
    print(f"Warning: Could not initialize Spotify client: {str(e)}")
    print("The application will run but song recommendations will not be available.")


@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')


@app.route('/detect-emotion', methods=['POST'])
def detect_emotion():
    """Detect emotion from a webcam frame."""
    try:
        data = request.get_json()
        
        if not data or 'image' not in data:
            return jsonify({
                'success': False,
                'error': 'No image data provided'
            }), 400
        
        image_data = data['image']
        
        # Detect emotion
        result = emotion_detector.detect_emotion_from_base64(image_data)
        
        if result.get('error'):
            return jsonify({
                'success': False,
                'error': result['error']
            }), 400
        
        if not result.get('face_detected'):
            return jsonify({
                'success': False,
                'error': 'No face detected. Please ensure your face is visible in the camera.',
                'face_detected': False
            }), 200
        
        return jsonify({
            'success': True,
            'emotion': result.get('emotion'),
            'confidence': result.get('confidence'),
            'all_emotions': result.get('all_emotions', {}),
            'face_detected': True,
            'summary': emotion_detector.get_emotion_summary(result)
        })
    
    except Exception as e:
        if DEBUG:
            traceback.print_exc()
        return jsonify({
            'success': False,
            'error': f'Error processing request: {str(e)}'
        }), 500


@app.route('/get-recommendations', methods=['POST'])
def get_recommendations():
    """Get song recommendations based on detected emotion."""
    try:
        if not spotify_client:
            return jsonify({
                'success': False,
                'error': 'Spotify API not configured. Please set up credentials.'
            }), 503
        
        data = request.get_json()
        
        if not data or 'emotion' not in data:
            return jsonify({
                'success': False,
                'error': 'No emotion provided'
            }), 400
        
        emotion = data['emotion']
        limit = data.get('limit', NUM_RECOMMENDATIONS)
        
        # Normalize emotion
        normalized_emotion = normalize_emotion(emotion)
        
        # Get recommendations
        recommendations = spotify_client.get_recommendations_for_emotion(
            normalized_emotion,
            limit=limit
        )
        
        if not recommendations:
            return jsonify({
                'success': False,
                'error': 'No recommendations found. Try again or check your internet connection.'
            }), 404
        
        return jsonify({
            'success': True,
            'emotion': normalized_emotion,
            'recommendations': recommendations,
            'count': len(recommendations)
        })
    
    except Exception as e:
        if DEBUG:
            traceback.print_exc()
        return jsonify({
            'success': False,
            'error': f'Error getting recommendations: {str(e)}'
        }), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'spotify_configured': spotify_client is not None
    })


if __name__ == '__main__':
    app.run(debug=DEBUG, host='0.0.0.0', port=5000)
