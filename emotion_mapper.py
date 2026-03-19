"""
Emotion-to-Music Mapping Module
Maps detected emotions to music genres and Spotify audio features.
"""
from typing import Dict, List, Tuple

# Emotion to Genre Mapping
EMOTION_GENRES = {
    'happy': ['pop', 'dance', 'electronic', 'house', 'edm'],
    'sad': ['blues', 'indie', 'acoustic', 'folk', 'sad'],
    'angry': ['rock', 'metal', 'punk', 'hardcore', 'alternative'],
    'surprise': ['electronic', 'pop', 'dance', 'trance'],
    'fear': ['ambient', 'classical', 'cinematic', 'dark ambient'],
    'disgust': ['alternative', 'indie rock', 'grunge', 'punk'],
    'neutral': ['jazz', 'chill', 'lo-fi', 'ambient', 'instrumental']
}

# Emotion to Audio Features Mapping
# Format: (min_valence, max_valence, min_energy, max_energy, min_danceability, max_danceability)
EMOTION_AUDIO_FEATURES = {
    'happy': {
        'valence': (0.7, 1.0),
        'energy': (0.6, 1.0),
        'danceability': (0.6, 1.0)
    },
    'sad': {
        'valence': (0.0, 0.4),
        'energy': (0.0, 0.5),
        'danceability': (0.0, 0.5)
    },
    'angry': {
        'valence': (0.3, 0.6),
        'energy': (0.7, 1.0),
        'danceability': (0.4, 0.7)
    },
    'surprise': {
        'valence': (0.5, 0.8),
        'energy': (0.6, 1.0),
        'danceability': (0.5, 0.9)
    },
    'fear': {
        'valence': (0.0, 0.3),
        'energy': (0.2, 0.6),
        'danceability': (0.0, 0.4)
    },
    'disgust': {
        'valence': (0.2, 0.5),
        'energy': (0.5, 0.9),
        'danceability': (0.3, 0.6)
    },
    'neutral': {
        'valence': (0.4, 0.6),
        'energy': (0.0, 0.4),
        'danceability': (0.3, 0.6)
    }
}


def get_genres_for_emotion(emotion: str) -> List[str]:
    """
    Get list of genres for a given emotion.
    
    Args:
        emotion: Detected emotion (happy, sad, angry, etc.)
    
    Returns:
        List of genre strings
    """
    emotion_lower = emotion.lower()
    return EMOTION_GENRES.get(emotion_lower, EMOTION_GENRES['neutral'])


def get_audio_features_for_emotion(emotion: str) -> Dict[str, Tuple[float, float]]:
    """
    Get audio feature ranges for a given emotion.
    
    Args:
        emotion: Detected emotion (happy, sad, angry, etc.)
    
    Returns:
        Dictionary with valence, energy, and danceability ranges
    """
    emotion_lower = emotion.lower()
    return EMOTION_AUDIO_FEATURES.get(emotion_lower, EMOTION_AUDIO_FEATURES['neutral'])


def get_search_query_for_emotion(emotion: str) -> str:
    """
    Generate a search query string for Spotify based on emotion.
    
    Args:
        emotion: Detected emotion
    
    Returns:
        Search query string combining genres
    """
    genres = get_genres_for_emotion(emotion)
    # Use the first genre as primary, or combine them
    return f"genre:{genres[0]}"


def normalize_emotion(emotion: str) -> str:
    """
    Normalize emotion string to match our mapping keys.
    
    Args:
        emotion: Raw emotion string from FER
    
    Returns:
        Normalized emotion string
    """
    emotion_lower = emotion.lower().strip()
    valid_emotions = ['happy', 'sad', 'angry', 'surprise', 'fear', 'disgust', 'neutral']
    
    if emotion_lower in valid_emotions:
        return emotion_lower
    
    # Handle variations
    emotion_mapping = {
        'happiness': 'happy',
        'sadness': 'sad',
        'anger': 'angry',
        'surprised': 'surprise',
        'scared': 'fear',
        'fearful': 'fear',
        'disgusted': 'disgust'
    }
    
    return emotion_mapping.get(emotion_lower, 'neutral')
