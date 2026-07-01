"""
YouTube Music Search using youtube-search library
"""
from youtube_search import YoutubeSearch
from config.config import YOUTUBE_CONFIG


class YouTubeMusicSearch:
    """
    Class for searching music on YouTube
    """
    
    def __init__(self):
        """Initialize YouTube search"""
        self.max_results = YOUTUBE_CONFIG['max_results']
        print("✓ YouTube Music Search initialized")
    
    def search_music(self, query, max_results=None):
        """
        Search for music on YouTube
        
        Args:
            query: Search query string
            max_results: Number of results (default: 10)
            
        Returns:
            list: List of video dictionaries with title, channel, url, duration
        """
        if max_results is None:
            max_results = self.max_results
        
        try:
            print(f"🔍 Searching YouTube for: '{query}'")
            
            results = YoutubeSearch(query, max_results=max_results).to_dict()
            
            music_results = []
            for video in results:
                music_results.append({
                    'title': video['title'],
                    'channel': video['channel'],
                    'url': f"https://www.youtube.com{video['url_suffix']}",
                    'duration': video.get('duration', 'N/A'),
                    'views': video.get('views', 'N/A')
                })
            
            print(f"✓ Found {len(music_results)} results")
            return music_results
            
        except Exception as e:
            print(f"✗ YouTube search error: {str(e)}")
            return []
    
    def search_by_emotion(self, emotion, max_results=None):
        """
        Search for music by emotion
        
        Args:
            emotion: Emotion string
            max_results: Number of results
            
        Returns:
            list: List of video dictionaries
        """
        # Map emotion to search query
        emotion_queries = {
            'happy': ['happy music', 'upbeat songs', 'feel good music'],
            'sad': ['sad songs', 'emotional music', 'heartbreak songs'],
            'angry': ['angry music', 'rock music', 'intense songs'],
            'neutral': ['chill music', 'lofi beats', 'relaxing music'],
            'fear': ['calming music', 'peaceful music', 'meditation music'],
            'surprise': ['exciting music', 'epic music', 'energetic songs'],
            'disgust': ['alternative rock', 'indie music', 'edgy songs']
        }
        
        queries = emotion_queries.get(emotion.lower(), ['music'])
        
        # Search with first query
        return self.search_music(queries[0], max_results)