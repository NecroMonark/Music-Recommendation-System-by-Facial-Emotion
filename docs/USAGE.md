# Usage Guide - Music Recommendation by Emotion

## Quick Start

### Basic Usage (Recommended for Beginners)

```bash
# Run the demo (single detection + auto-open YouTube)
python main.py --mode demo
```

This will:
1. Open your webcam
2. Sample 30 frames for emotion
3. Show recommendations
4. Automatically open YouTube

### Advanced Usage

```bash
# Custom number of samples (more accurate)
python main.py --mode detect --samples 50

# Continuous monitoring
python main.py --mode stream

# Offline mode (no YouTube)
python main.py --mode detect --no-youtube
```

## Tips for Best Results

### For Emotion Detection

1. **Good Lighting**: Ensure your face is well-lit
2. **Clear View**: Face the camera directly
3. **Express Clearly**: Show the emotion you want detected
4. **Stay Still**: Keep your head relatively steady during sampling
5. **Multiple Samples**: Use 30+ samples for better accuracy

### For Music Recommendations

1. **Customize Database**: Add your favorite songs to `music_by_emotion.csv`
2. **Adjust Queries**: Modify search terms in `config.py`
3. **Increase Results**: Use `--songs` parameter for more options

## Command Reference

| Command | Description |
|---------|-------------|
| `python main.py --mode detect` | Single emotion detection |
| `python main.py --mode stream` | Continuous emotion stream |
| `python main.py --mode demo` | Auto-open YouTube demo |
| `--samples N` | Number of frames to sample (default: 30) |
| `--no-youtube` | Disable YouTube search |
| `--help` | Show all options |

## Web Interface

```bash
streamlit run app.py
```

Features:
- Upload images or use webcam
- View emotion breakdown
- Click to play videos
- Clean, modern UI