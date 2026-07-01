"""
Music Recommendation System by Facial Emotion
Main Entry Point

Author: Your Name
Version: 1.0.0
"""
import sys
import argparse
from src.emotion_detector.real_time_detector import RealTimeEmotionDetector
from src.music_recommender.recommender import MusicRecommender


def main():
    """Main function to run the music recommendation system"""
    
    print("\n" + "="*60)
    print("🎵 Music Recommendation System by Facial Emotion 🎭")
    print("="*60 + "\n")
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Music Recommendation System by Facial Emotion')
    parser.add_argument('--mode', type=str, default='detect', 
                       choices=['detect', 'stream', 'demo'],
                       help='Operation mode: detect (single sample), stream (continuous), demo')
    parser.add_argument('--no-youtube', action='store_true',
                       help='Disable YouTube search (use local database only)')
    parser.add_argument('--samples', type=int, default=30,
                       help='Number of frames to sample (default: 30)')
    
    args = parser.parse_args()
    
    try:
        # Initialize components
        print("🔧 Initializing components...")
        emotion_detector = RealTimeEmotionDetector()
        music_recommender = MusicRecommender()
        
        print("✓ All components initialized successfully!\n")
        
        if args.mode == 'detect':
            # Single emotion detection and recommendation
            print("📹 Mode: Single Emotion Detection")
            print("Please allow camera access when prompted\n")
            
            # Detect emotion
            dominant_emotion, confidence, all_emotions = emotion_detector.detect_emotion_realtime(
                num_samples=args.samples
            )
            
            if dominant_emotion:
                # Recommend music
                use_youtube = not args.no_youtube
                recommendations = music_recommender.recommend_by_emotion(
                    emotion=dominant_emotion,
                    num_songs=5,
                    use_youtube=use_youtube
                )
                
                # Display results
                music_recommender.display_recommendations(recommendations)
                
                # Ask if user wants to open YouTube
                if use_youtube:
                    open_yt = input("\n🎥 Open YouTube with music search? (y/n): ").lower()
                    if open_yt == 'y':
                        music_recommender.open_youtube_music(dominant_emotion)
            
            else:
                print("\n✗ Failed to detect emotion. Please try again.")
        
        elif args.mode == 'stream':
            # Continuous emotion detection stream
            print("📹 Mode: Continuous Emotion Stream")
            print("Press 's' to sample emotion, 'q' to quit\n")
            emotion_detector.stream_emotion()
        
        elif args.mode == 'demo':
            # Full demo mode
            print("📹 Mode: Demo (Single Detection + Auto Open YouTube)")
            
            # Detect emotion
            dominant_emotion, confidence, _ = emotion_detector.detect_emotion_realtime(
                num_samples=args.samples
            )
            
            if dominant_emotion:
                # Recommend and open YouTube automatically
                recommendations = music_recommender.recommend_by_emotion(
                    emotion=dominant_emotion,
                    num_songs=5,
                    use_youtube=True
                )
                
                music_recommender.display_recommendations(recommendations)
                music_recommender.open_youtube_music(dominant_emotion)
            else:
                print("\n✗ Failed to detect emotion.")
    
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted by user. Exiting...")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    
    print("\n✅ Program completed successfully!\n")


if __name__ == "__main__":
    main()