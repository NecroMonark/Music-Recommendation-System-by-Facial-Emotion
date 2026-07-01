"""
Music Recommender - Main recommendation engine
"""
import random
from .music_database import MusicDatabase
from .youtube_search import YouTubeMusicSearch
from config.config import EMOTION_MUSIC_MAPPING


class MusicRecommender:
    """
    Main music recommendation engine based on emotion
    """
    
    def __init__(self):
        """Initialize the recommender"""
        self.music_db = MusicDatabase()
        self.youtube_search = YouTubeMusicSearch()
        print("✓ Music Recommender initialized")
    
    def recommend_by_emotion(self, emotion, num_songs=5, use_youtube=True):
        """
        Recommend songs based on detected emotion
        
        Args:
            emotion: Detected emotion string
            num_songs: Number of songs to recommend
            use_youtube: If True, use YouTube search; if False, use local database
            
        Returns:
            dict: Recommendation results
        """
        print(f"\n🎵 Recommending music for emotion: {emotion.upper()}")
        
        results = {
            'emotion': emotion,
            'playlist_name': EMOTION_MUSIC_MAPPING.get(
                emotion.lower(), 
                EMOTION_MUSIC_MAPPING['neutral']
            )['playlist_name'],
            'songs': [],
            'youtube_search_url': None
        }
        
        if use_youtube:
            # Use YouTube search for real-time recommendations
            search_queries = self.music_db.get_youtube_query(emotion)
            
            if search_queries:
                print(f"🔍 Searching YouTube with: {search_queries[0]}")
                youtube_results = self.youtube_search.search_music(
                    query=search_queries[0],
                    max_results=num_songs
                )
                
                if youtube_results:
                    results['songs'] = youtube_results
                    results['youtube_search_url'] = (
                        f"https://www.youtube.com/results?search_query={search_queries[0].replace(' ', '+')}"
                    )
                else:
                    # Fallback to database
                    print("⚠ YouTube search failed, using local database")
                    results['songs'] = self.music_db.get_songs_by_emotion(emotion, num_songs)
            else:
                results['songs'] = self.music_db.get_songs_by_emotion(emotion, num_songs)
        else:
            # Use local database only
            results['songs'] = self.music_db.get_songs_by_emotion(emotion, num_songs)
        
        return results
    
    def recommend_from_multiple_emotions(self, emotions_list, num_songs=5):
        """
        Recommend songs from multiple detected emotions
        
        Args:
            emotions_list: List of detected emotions (from multiple frames)
            num_songs: Number of songs to recommend
            
        Returns:
            dict: Recommendation results
        """
        # Find most common emotion
        from collections import Counter
        emotion_counter = Counter(emotions_list)
        dominant_emotion = emotion_counter.most_common(1)[0][0]
        
        print(f"\n📊 Emotion distribution: {dict(emotion_counter)}")
        print(f"🎯 Dominant emotion: {dominant_emotion.upper()}")
        
        return self.recommend_by_emotion(dominant_emotion, num_songs)
    
    def display_recommendations(self, recommendations):
        """
        Display recommendations in a formatted way
        
        Args:
            recommendations: Results from recommend_by_emotion()
        """
        print("\n" + "="*60)
        print(f"🎵 PLAYLIST: {recommendations['playlist_name']}")
        print(f"🎭 Emotion: {recommendations['emotion'].upper()}")
        print("="*60)
        
        if recommendations['songs']:
            print(f"\n📋 Recommended Songs ({len(recommendations['songs'])}):")
            print("-"*60)
            
            for i, song in enumerate(recommendations['songs'], 1):
                if isinstance(song, dict):
                    title = song.get('title', 'Unknown Title')
                    channel = song.get('channel', 'Unknown Artist')
                    url = song.get('url', '#')
                    print(f"{i}. {title}")
                    print(f"   Artist: {channel}")
                    print(f"   Watch: {url}")
                    print()
                else:
                    print(f"{i}. {song}")
            
            if recommendations.get('youtube_search_url'):
                print("-"*60)
                print(f"🔗 Full Search Results: {recommendations['youtube_search_url']}")
        else:
            print("\n⚠ No songs found for this emotion")
        
        print("="*60 + "\n")
    
    def open_youtube_music(self, emotion):
        """
        Open YouTube with music search for the emotion
        
        Args:
            emotion: Emotion string
        """
        import webbrowser
        
        search_queries = self.music_db.get_youtube_query(emotion)
        
        if search_queries:
            query = search_queries[0].replace(' ', '+')
            url = f"https://www.youtube.com/results?search_query={query}"
            
            print(f"\n🌐 Opening YouTube: {url}")
            webbrowser.open(url)