"""
Music Database Manager
"""
import pandas as pd
import os
from config.config import EMOTION_MUSIC_MAPPING


class MusicDatabase:
    """
    Class to manage music database by emotion
    """
    
    def __init__(self, csv_path='data/music_dataset/music_by_emotion.csv'):
        """
        Initialize music database
        
        Args:
            csv_path: Path to CSV file containing music data
        """
        self.csv_path = csv_path
        self.df = None
        self.load_database()
    
    def load_database(self):
        """Load music database from CSV file"""
        if os.path.exists(self.csv_path):
            self.df = pd.read_csv(self.csv_path)
            print(f"✓ Loaded {len(self.df)} songs from database")
        else:
            # Create default database if not exists
            self.create_default_database()
    
    def create_default_database(self):
        """Create default music database"""
        # Create data directory if not exists
        os.makedirs(os.path.dirname(self.csv_path), exist_ok=True)
        
        # Create default dataframe from mapping
        data = []
        for emotion, config in EMOTION_MUSIC_MAPPING.items():
            for keyword in config['keywords']:
                data.append({
                    'emotion': emotion,
                    'song_title': f'{emotion.title()} Music',
                    'artist': 'Various Artists',
                    'genre': 'Mixed',
                    'year': 2024,
                    'youtube_query': keyword
                })
        
        self.df = pd.DataFrame(data)
        self.df.to_csv(self.csv_path, index=False)
        print(f"✓ Created default music database with {len(self.df)} entries")
    
    def get_songs_by_emotion(self, emotion, top_n=10):
        """
        Get songs for a specific emotion
        
        Args:
            emotion: Emotion string (e.g., 'happy', 'sad')
            top_n: Number of songs to return
            
        Returns:
            list: List of song dictionaries
        """
        if self.df is None:
            return []
        
        # Filter by emotion
        emotion_df = self.df[self.df['emotion'] == emotion.lower()]
        
        if len(emotion_df) == 0:
            # Return fallback songs for unknown emotions
            print(f"⚠ No songs found for emotion '{emotion}', using neutral songs")
            emotion_df = self.df[self.df['emotion'] == 'neutral']
        
        return emotion_df.head(top_n).to_dict('records')
    
    def get_youtube_query(self, emotion):
        """
        Get YouTube search query for an emotion
        
        Args:
            emotion: Emotion string
            
        Returns:
            list: List of search queries
        """
        if emotion.lower() in EMOTION_MUSIC_MAPPING:
            return EMOTION_MUSIC_MAPPING[emotion.lower()]['keywords']
        else:
            # Default to neutral
            return EMOTION_MUSIC_MAPPING['neutral']['keywords']
    
    def add_song(self, emotion, song_title, artist, genre='Mixed', year=2024):
        """
        Add a new song to the database
        
        Args:
            emotion: Emotion category
            song_title: Title of the song
            artist: Artist name
            genre: Genre of the song
            year: Release year
        """
        # Get YouTube query for this emotion
        queries = self.get_youtube_query(emotion)
        youtube_query = queries[0] if queries else 'music'
        
        new_song = {
            'emotion': emotion.lower(),
            'song_title': song_title,
            'artist': artist,
            'genre': genre,
            'year': year,
            'youtube_query': youtube_query
        }
        
        # Add to dataframe
        new_row = pd.DataFrame([new_song])
        self.df = pd.concat([self.df, new_row], ignore_index=True)
        
        # Save to CSV
        self.df.to_csv(self.csv_path, index=False)
        print(f"✓ Added '{song_title}' by {artist} to {emotion} category")
    
    def get_all_emotions(self):
        """Get list of all emotion categories"""
        if self.df is None:
            return []
        return self.df['emotion'].unique().tolist()
    
    def get_stats(self):
        """Get database statistics"""
        if self.df is None:
            return {}
        
        return {
            'total_songs': len(self.df),
            'emotions': self.df['emotion'].nunique(),
            'songs_per_emotion': self.df['emotion'].value_counts().to_dict()
        }