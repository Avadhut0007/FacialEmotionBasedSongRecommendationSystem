"""
Spotify API Client Module for fetching song recommendations.
"""
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from typing import List, Dict, Optional
import random
from config import SPOTIFY_CLIENT_ID, SPOTIFY_CLIENT_SECRET
from emotion_mapper import get_genres_for_emotion, get_audio_features_for_emotion, normalize_emotion


class SpotifyClient:
    """Client for interacting with Spotify Web API."""
    
    def __init__(self):
        """Initialize Spotify client with credentials."""
        if not SPOTIFY_CLIENT_ID or not SPOTIFY_CLIENT_SECRET:
            raise ValueError("Spotify API credentials not configured. Please set SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET in .env file")
        
        client_credentials_manager = SpotifyClientCredentials(
            client_id=SPOTIFY_CLIENT_ID,
            client_secret=SPOTIFY_CLIENT_SECRET
        )
        self.sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)
    
    def search_tracks_by_genre(self, genre: str, limit: int = 50) -> List[Dict]:
        """
        Search for tracks by genre.
        
        Args:
            genre: Genre name
            limit: Maximum number of results
        
        Returns:
            List of track dictionaries
        """
        try:
            query = f"genre:{genre}"
            results = self.sp.search(q=query, type='track', limit=limit, market='US')
            return results.get('tracks', {}).get('items', [])
        except Exception as e:
            print(f"Error searching tracks by genre: {str(e)}")
            return []
    
    def get_audio_features(self, track_ids: List[str]) -> List[Dict]:
        """
        Get audio features for multiple tracks.
        
        Args:
            track_ids: List of Spotify track IDs
        
        Returns:
            List of audio feature dictionaries
        """
        try:
            # Spotify API allows up to 100 IDs at a time
            features = []
            for i in range(0, len(track_ids), 100):
                batch = track_ids[i:i+100]
                batch_features = self.sp.audio_features(batch)
                features.extend([f for f in batch_features if f is not None])
            return features
        except Exception as e:
            print(f"Error getting audio features: {str(e)}")
            return []
    
    def filter_tracks_by_features(self, tracks: List[Dict], audio_features: Dict[str, tuple], limit: int = 10) -> List[Dict]:
        """
        Filter tracks based on audio feature ranges.
        
        Args:
            tracks: List of track dictionaries
            audio_features: Dictionary with valence, energy, danceability ranges
            limit: Maximum number of tracks to return
        
        Returns:
            Filtered list of tracks with matching audio features
        """
        if not tracks:
            return []
        
        track_ids = [track['id'] for track in tracks]
        features_list = self.get_audio_features(track_ids)
        
        # Create a mapping of track_id to features
        features_map = {f['id']: f for f in features_list if f}
        
        # Filter tracks based on audio features
        filtered_tracks = []
        valence_range = audio_features.get('valence', (0.0, 1.0))
        energy_range = audio_features.get('energy', (0.0, 1.0))
        danceability_range = audio_features.get('danceability', (0.0, 1.0))
        
        for track in tracks:
            track_id = track['id']
            if track_id in features_map:
                features = features_map[track_id]
                valence = features.get('valence', 0.5)
                energy = features.get('energy', 0.5)
                danceability = features.get('danceability', 0.5)
                
                # Check if features are within the desired ranges
                if (valence_range[0] <= valence <= valence_range[1] and
                    energy_range[0] <= energy <= energy_range[1] and
                    danceability_range[0] <= danceability <= danceability_range[1]):
                    filtered_tracks.append(track)
        
        # If we don't have enough filtered tracks, add some that are close
        if len(filtered_tracks) < limit:
            for track in tracks:
                if track['id'] not in [t['id'] for t in filtered_tracks]:
                    filtered_tracks.append(track)
                    if len(filtered_tracks) >= limit:
                        break
        
        return filtered_tracks[:limit]
    
    def get_recommendations_for_emotion(self, emotion: str, limit: int = 10) -> List[Dict]:
        """
        Get song recommendations based on detected emotion.
        
        Args:
            emotion: Detected emotion
            limit: Number of recommendations to return
        
        Returns:
            List of recommended tracks with metadata
        """
        try:
            normalized_emotion = normalize_emotion(emotion)
            genres = get_genres_for_emotion(normalized_emotion)
            audio_features = get_audio_features_for_emotion(normalized_emotion)
            
            # Search tracks from multiple genres
            all_tracks = []
            for genre in genres[:3]:  # Use top 3 genres
                tracks = self.search_tracks_by_genre(genre, limit=30)
                all_tracks.extend(tracks)
            
            # Remove duplicates
            seen_ids = set()
            unique_tracks = []
            for track in all_tracks:
                if track['id'] not in seen_ids:
                    seen_ids.add(track['id'])
                    unique_tracks.append(track)
            
            # Filter by audio features
            filtered_tracks = self.filter_tracks_by_features(unique_tracks, audio_features, limit=limit * 2)
            
            # Randomize and limit results
            random.shuffle(filtered_tracks)
            selected_tracks = filtered_tracks[:limit]
            
            # Format track information
            recommendations = []
            for track in selected_tracks:
                artists = [artist['name'] for artist in track.get('artists', [])]
                album = track.get('album', {})
                images = album.get('images', [])
                album_art = images[0]['url'] if images else None
                
                recommendations.append({
                    'id': track['id'],
                    'name': track['name'],
                    'artists': ', '.join(artists),
                    'album': album.get('name', 'Unknown'),
                    'preview_url': track.get('preview_url'),
                    'spotify_url': track.get('external_urls', {}).get('spotify', ''),
                    'album_art': album_art,
                    'duration_ms': track.get('duration_ms', 0)
                })
            
            return recommendations
        
        except Exception as e:
            print(f"Error getting recommendations: {str(e)}")
            return []
    
    def format_track_duration(self, duration_ms: int) -> str:
        """
        Format track duration from milliseconds to MM:SS.
        
        Args:
            duration_ms: Duration in milliseconds
        
        Returns:
            Formatted duration string
        """
        seconds = duration_ms // 1000
        minutes = seconds // 60
        seconds = seconds % 60
        return f"{minutes}:{seconds:02d}"
