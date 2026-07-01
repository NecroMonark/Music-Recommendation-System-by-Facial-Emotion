"""
Streamlit Web Interface for Music Recommendation System
"""
import streamlit as st
import cv2
import numpy as np
import tempfile
import os
from src.emotion_detector.emotion_model import EmotionModel
from src.music_recommender.recommender import MusicRecommender
from src.utils.helpers import create_emotion_summary


# Page configuration
st.set_page_config(
    page_title="Music by Emotion",
    page_icon="🎵",
    layout="wide"
)

# Title
st.title("🎵 Music Recommendation System by Facial Emotion 🎭")
st.markdown("""
**Upload an image or capture from webcam** to detect your emotion and get personalized music recommendations!
""")

# Initialize session state
if 'emotion_model' not in st.session_state:
    st.session_state.emotion_model = EmotionModel()
if 'recommender' not in st.session_state:
    st.session_state.recommender = MusicRecommender()

# Sidebar
st.sidebar.header("⚙️ Settings")
use_webcam = st.sidebar.checkbox("Use Webcam", value=False)
max_songs = st.sidebar.slider("Number of Songs", 3, 10, 5)

# Main content
col1, col2 = st.columns(2)

with col1:
    st.header("📸 Input")
    
    if use_webcam:
        # Webcam capture
        st.info("📹 Click 'Capture from Webcam' button below")
        
        if st.button("📷 Capture from Webcam", key="webcam_capture"):
            cap = cv2.VideoCapture(0)
            
            ret, frame = cap.read()
            if ret:
                # Save frame temporarily
                _, buffer = cv2.imencode('.jpg', frame)
                temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.jpg')
                temp_file.write(buffer.tobytes())
                temp_file.close()
                
                st.session_state.uploaded_image = temp_file.name
                cap.release()
                st.success("✓ Image captured!")
            else:
                st.error("✗ Failed to capture from webcam")
    else:
        # File uploader
        uploaded_file = st.file_uploader("Choose an image...", type=['jpg', 'jpeg', 'png'])
        
        if uploaded_file is not None:
            # Save uploaded file temporarily
            temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.jpg')
            temp_file.write(uploaded_file.getvalue())
            temp_file.close()
            
            st.session_state.uploaded_image = temp_file.name
            
            # Display image
            image = cv2.imread(temp_file.name)
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            st.image(image_rgb, use_column_width=True)

with col2:
    st.header("🎭 Detected Emotion & Recommendations")
    
    if 'uploaded_image' in st.session_state:
        if st.button("🔍 Detect Emotion & Recommend Music", key="detect_btn"):
            with st.spinner("🤖 Analyzing emotion..."):
                try:
                    # Detect emotion
                    image_path = st.session_state.uploaded_image
                    result = st.session_state.emotion_model.detect_emotion(image_path=image_path)
                    
                    if result:
                        dominant_emotion = result['dominant_emotion']
                        emotion_dict = result['emotion']
                        confidence = emotion_dict.get(dominant_emotion, 0)
                        
                        # Display emotion
                        st.success("✓ Emotion Detected!")
                        
                        st.metric("Dominant Emotion", dominant_emotion.title().upper())
                        st.metric("Confidence", f"{confidence:.1%}")
                        
                        # Emotion breakdown
                        st.subheader("Emotion Breakdown")
                        st.write(emotion_dict)
                        
                        # Get recommendations
                        st.subheader("🎵 Music Recommendations")
                        recommendations = st.session_state.recommender.recommend_by_emotion(
                            emotion=dominant_emotion,
                            num_songs=max_songs,
                            use_youtube=True
                        )
                        
                        # Display recommendations
                        for i, song in enumerate(recommendations['songs'], 1):
                            with st.expander(f"{i}. {song['title']}"):
                                st.write(f"**Artist:** {song['channel']}")
                                st.write(f"**Duration:** {song['duration']}")
                                st.video(song['url'])
                        
                        # Open YouTube link
                        if recommendations.get('youtube_search_url'):
                            st.markdown(
                                f"[🔗 View all results on YouTube]({recommendations['youtube_search_url']})",
                                unsafe_allow_html=True
                            )
                    
                    else:
                        st.error("✗ Could not detect emotion. Please try a clearer image.")
                
                except Exception as e:
                    st.error(f"✗ Error: {str(e)}")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <h4>🎵 Music Recommendation System by Facial Emotion 🎭</h4>
    <p>Built with OpenCV, DeepFace, TensorFlow & YouTube API</p>
</div>
""", unsafe_allow_html=True)