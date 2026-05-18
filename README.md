# AI Voice Assistant Chatbot

A Python-based voice assistant that can listen to voice commands, process them using AI, and respond with both text and audio output.

## Features

- **Voice Recognition**: Listen and process voice commands using Google Speech Recognition
- **AI Processing**: Process commands using OpenRouter AI API
- **Text-to-Speech**: Respond with audio using Google Text-to-Speech (gTTS)
- **Web Integration**: Open websites (Google, Facebook, YouTube, LinkedIn)
- **Music Player**: Play songs from a pre-configured music library on YouTube
- **News Reader**: Fetch and read the latest news headlines

## Requirements

- Python 3.7+
- Microphone for voice input
- Internet connection

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/chatbot.git
cd chatbot
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
   - **Windows**: `venv\Scripts\activate`
   - **Mac/Linux**: `source venv/bin/activate`

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Set up environment variables:
   - Copy `.env.example` to `.env`
   - Add your API keys to `.env`:
     - Get NEWS_API_KEY from [newsapi.org](https://newsapi.org/)
     - Get OPENROUTER_API_KEY from [openrouter.ai](https://openrouter.ai/)

```bash
cp .env.example .env
```

## Usage

Run the chatbot:
```bash
python main.py
```

Say "suno" to activate the assistant, then give your command.

### Available Commands

- **Web Browsing**: "open google", "open facebook", "open youtube", "open linkedin"
- **Music**: "play [song_name]" - Plays songs from the music library
- **News**: "news" - Reads the latest news headlines
- **General AI**: Any other command is processed by the AI assistant

## Music Library

Add songs to the music library in `musicLibrary.py`:

```python
music = {
    "song_name": "https://www.youtube.com/watch?v=VIDEO_ID",
}
```

## Configuration

### API Keys

This project requires two API keys:

1. **News API** - Get free API key from [newsapi.org](https://newsapi.org/)
2. **OpenRouter API** - Get free API key from [openrouter.ai](https://openrouter.ai/)

Store these in a `.env` file (see `.env.example`).

## Project Structure

```
chatbot/
├── main.py              # Main application
├── musicLibrary.py      # Music library mappings
├── requirements.txt     # Python dependencies
├── .env.example         # Example environment configuration
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## Troubleshooting

### "Google Speech Recognition could not understand audio"
- Speak clearly and adjust microphone settings
- Ensure you're in a quiet environment

### "Could not request results from Google Speech Recognition service"
- Check your internet connection
- Verify Google Speech API is accessible

### "Error fetching news"
- Verify your NEWS_API_KEY is correct and valid
- Check your internet connection

### Audio playback issues
- Ensure pygame is properly installed
- Check that your audio device is working
- Verify you have temp.mp3 write permissions in the project directory

## Future Enhancements

- [ ] Add more AI models
- [ ] Support for multiple languages
- [ ] Enhanced music library search
- [ ] Custom command/macro support
- [ ] Web interface
- [ ] Database for command history

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Contributing

Contributions are welcome! Please feel free to submit pull requests.

## Author

Created as a personal AI assistant project.
