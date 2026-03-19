# Facial Emotion-Based Song Recommendation System

A web application that detects facial emotions from webcam input and recommends songs from Spotify based on your emotional state.

## Features

- **Real-time Emotion Detection**: Uses FER (Facial Expression Recognition) library to detect emotions from webcam feed
- **Smart Music Mapping**: Maps emotions to both music genres and Spotify audio features (valence, energy, danceability)
- **Spotify Integration**: Fetches personalized song recommendations from Spotify API
- **Modern Web Interface**: Clean, responsive UI with real-time webcam capture
- **Audio Previews**: Play 30-second previews of recommended tracks
- **Direct Spotify Links**: Open tracks directly in Spotify

## Prerequisites

- Python 3.8 or higher
- Webcam/camera access
- Spotify Developer Account (for API credentials)

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd C:\Python
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - Windows (PowerShell):
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - Windows (Command Prompt):
     ```cmd
     venv\Scripts\activate.bat
     ```
   - Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Spotify API Setup

1. **Create a Spotify Developer Account:**
   - Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
   - Log in with your Spotify account

2. **Create a New App:**
   - Click "Create an App"
   - Fill in the app name and description
   - Accept the terms and conditions

3. **Get Your Credentials:**
   - After creating the app, you'll see your **Client ID** and **Client Secret**
   - Copy these values

4. **Configure Environment Variables:**
   - Create a `.env` file in the project root directory:
     ```
     SPOTIFY_CLIENT_ID=your_client_id_here
     SPOTIFY_CLIENT_SECRET=your_client_secret_here
     SPOTIFY_REDIRECT_URI=http://localhost:5000/callback
     NUM_RECOMMENDATIONS=10
     DEBUG=False
     ```
   - Replace `your_client_id_here` and `your_client_secret_here` with your actual credentials

## Running the Application

1. **Start the Flask server:**
   ```bash
   python app.py
   ```

2. **Open your web browser:**
   - Navigate to `http://localhost:5000`
   - Allow camera access when prompted

3. **Use the application:**
   - Click "Start Camera" to begin
   - Position your face in front of the camera
   - Click "Capture & Detect Emotion" to analyze your facial expression
   - Click "Get Song Recommendations" to receive personalized music suggestions

## Project Structure

```
FacialEmotionBasedSongRecommendationSystem/
├── app.py                 # Main Flask application
├── emotion_detector.py    # FER-based emotion detection
├── spotify_client.py      # Spotify API integration
├── emotion_mapper.py      # Maps emotions to music preferences
├── config.py             # Configuration and credentials
├── requirements.txt      # Python dependencies
├── README.md             # This file
├── .env                  # Environment variables (create this)
├── templates/
│   └── index.html        # Main web interface
└── static/
    └── style.css         # Styling
```

## How It Works

1. **Emotion Detection:**
   - Captures video frame from webcam
   - Uses FER library to detect facial expressions
   - Identifies the dominant emotion (happy, sad, angry, surprise, fear, disgust, neutral)

2. **Emotion-to-Music Mapping:**
   - Maps detected emotion to relevant music genres
   - Maps emotion to Spotify audio features (valence, energy, danceability)
   - Example: Happy → Pop/Dance genres with high valence, energy, and danceability

3. **Spotify Integration:**
   - Searches Spotify for tracks matching the genre
   - Filters tracks by audio features
   - Returns personalized recommendations with metadata

## Emotion Mappings

| Emotion | Genres | Audio Features |
|---------|--------|----------------|
| Happy | Pop, Dance, Electronic | High valence (0.7-1.0), High energy (0.6-1.0), High danceability (0.6-1.0) |
| Sad | Blues, Indie, Acoustic | Low valence (0.0-0.4), Low energy (0.0-0.5), Low danceability (0.0-0.5) |
| Angry | Rock, Metal, Punk | Medium valence (0.3-0.6), High energy (0.7-1.0), Medium danceability (0.4-0.7) |
| Surprise | Electronic, Pop, Dance | Medium-high valence (0.5-0.8), High energy (0.6-1.0), High danceability (0.5-0.9) |
| Fear | Ambient, Classical | Low valence (0.0-0.3), Low-medium energy (0.2-0.6), Low danceability (0.0-0.4) |
| Disgust | Alternative, Indie Rock | Low-medium valence (0.2-0.5), Medium-high energy (0.5-0.9), Medium danceability (0.3-0.6) |
| Neutral | Jazz, Chill, Lo-fi | Medium valence (0.4-0.6), Low energy (0.0-0.4), Medium danceability (0.3-0.6) |

## Troubleshooting

### Camera Not Working
- Ensure you've granted camera permissions in your browser
- Check that no other application is using the camera
- Try refreshing the page and allowing camera access again

### Spotify API Errors
- Verify your credentials in the `.env` file
- Ensure your Spotify app is active in the developer dashboard
- Check your internet connection

### No Face Detected
- Ensure good lighting
- Position your face clearly in front of the camera
- Remove any obstructions (glasses, masks, etc.) if possible

### Installation Issues
- Make sure you're using Python 3.8 or higher
- Try upgrading pip: `python -m pip install --upgrade pip`
- For FER library issues on Windows, you may need to install Visual C++ Redistributable

## API Endpoints

- `GET /` - Main application page
- `POST /detect-emotion` - Detect emotion from image
  - Request body: `{ "image": "base64_encoded_image" }`
  - Response: `{ "success": true, "emotion": "happy", "confidence": 0.85, ... }`
- `POST /get-recommendations` - Get song recommendations
  - Request body: `{ "emotion": "happy", "limit": 10 }`
  - Response: `{ "success": true, "recommendations": [...], ... }`
- `GET /health` - Health check endpoint

## Technologies Used

- **Flask**: Web framework
- **FER**: Facial Expression Recognition library
- **OpenCV**: Computer vision and webcam capture
- **Spotipy**: Spotify Web API client
- **HTML5/CSS3/JavaScript**: Frontend interface

## License

This project is open source and available for educational purposes.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## Acknowledgments

- FER library by [Justin Shenk](https://github.com/justinshenk/fer)
- Spotify Web API
- OpenCV community
