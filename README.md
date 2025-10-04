# C.O.R.T.E.X. - Cognitive Operational Response & Task Execution Matrix

A sophisticated, voice-controlled AI assistant that runs locally with advanced features including wake word detection, natural language processing, and system integration.

## 🚀 Features

- **Voice Recognition**: Advanced speech recognition with ambient noise calibration
- **Wake Word Detection**: Offline wake word detection using Picovoice Porcupine
- **Text-to-Speech**: Multiple voice profiles and offline TTS capabilities
- **Natural Language Processing**: Integration with OpenAI GPT-4 for intelligent responses
- **Long-term Memory**: Persistent memory using ChromaDB for contextual conversations
- **System Integration**: Control system functions, monitor resources, and manage applications
- **Futuristic GUI**: Beautiful PyQt6 interface with animated visualizations
- **Proactive Assistance**: Intelligent background monitoring and assistance

## 📋 Requirements

- Python 3.10+
- Windows 10/11 (tested on Windows)
- Microphone access
- Internet connection (for speech recognition and AI features)

## 🛠️ Installation

### 1. Clone and Setup

```bash
git clone <repository-url>
cd CORTEX_AI
```

### 2. Create Virtual Environment

```bash
python -m venv cortex_env
cortex_env\Scripts\activate  # Windows
# or
source cortex_env/bin/activate  # Linux/Mac
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

Create `config/config.env` with your API keys:

```env
# Picovoice Access Key (get from https://console.picovoice.ai/)
PICOVOICE_ACCESS_KEY=your_picovoice_access_key_here

# OpenAI API Key (get from https://platform.openai.com/api-keys)
OPENAI_API_KEY=your_openai_api_key_here

# Weather API Key (get from https://openweathermap.org/api)
WEATHER_API_KEY=your_weather_api_key_here

# C.O.R.T.E.X. Settings
WAKE_WORD=Cortex
DEFAULT_VOICE_RATE=180
DEFAULT_VOICE_VOLUME=0.8
MEMORY_DB_PATH=config/cortex_memory.db
```

## 🎯 Quick Start

### Basic Usage

```bash
python main.py
```

### Testing Individual Components

```bash
# Test Text-to-Speech
python modules/speaker.py

# Test Voice Recognition
python modules/listener.py

# Test Wake Word Detection
python modules/wake_word.py
```

## 🏗️ Architecture

### Core Modules

- **`main.py`**: Main application orchestrator
- **`modules/speaker.py`**: Advanced TTS system with voice profiles
- **`modules/listener.py`**: Robust voice recognition with noise calibration
- **`modules/wake_word.py`**: Offline wake word detection
- **`modules/command_processor.py`**: Intent-based command processing (Phase 2)
- **`modules/language_model.py`**: AI integration (Phase 2)
- **`modules/memory.py`**: Long-term memory system (Phase 2)
- **`modules/system_control.py`**: System integration (Phase 3)
- **`gui.py`**: Futuristic PyQt6 interface (Phase 3)

### Project Structure

```
CORTEX_AI/
├── main.py                 # Main application
├── requirements.txt        # Dependencies
├── README.md              # This file
├── config/
│   ├── config.env         # Configuration (create this)
│   └── cortex_memory.db   # Memory database (auto-created)
├── modules/               # Core modules
│   ├── speaker.py         # TTS system
│   ├── listener.py        # Voice recognition
│   ├── wake_word.py       # Wake word detection
│   └── ...                # Additional modules
├── assets/                # Sound effects and icons
│   └── activate.wav     # Activation sound
└── plugins/               # Extensible plugins
```

## 🎙️ Usage

### Voice Commands

Once C.O.R.T.E.X. is running, say "Cortex" to activate, then try:

- "What time is it?"
- "What's the date?"
- "Who are you?"
- "Help me"
- "Goodbye"

### Manual Activation

If wake word detection isn't working, C.O.R.T.E.X. will fall back to manual activation mode where you can press Enter to activate.

## 🔧 Configuration

### Voice Settings

Adjust voice parameters in the Speaker class:

```python
speaker = Speaker(rate=180, volume=0.8)
speaker.set_voice_profile('professional', rate=160, volume=0.8)
```

### Recognition Settings

Configure voice recognition sensitivity:

```python
listener = Listener(energy_threshold=300, pause_threshold=0.8)
```

### Wake Word Settings

Change wake word or sensitivity:

```python
detector = WakeWordDetector(wake_word="Cortex", sensitivity=0.5)
```

## 🚧 Development Roadmap

### Phase 1: Core (✅ Complete)
- [x] Voice recognition with noise calibration
- [x] Text-to-speech with multiple profiles
- [x] Wake word detection
- [x] Basic command processing

### Phase 2: Intelligence (🔄 In Progress)
- [ ] OpenAI GPT-4 integration
- [ ] Long-term memory with ChromaDB
- [ ] Advanced command processing
- [ ] Contextual conversations

### Phase 3: Integration (📋 Planned)
- [ ] System control and monitoring
- [ ] PyQt6 GUI with animations
- [ ] Proactive assistance engine
- [ ] Calendar and email integration

### Phase 4: Expansion (📋 Planned)
- [ ] Smart home integration
- [ ] Plugin system
- [ ] Advanced personalization
- [ ] Cloud TTS integration

## 🐛 Troubleshooting

### Common Issues

1. **Microphone not working**
   - Check microphone permissions
   - Try different audio devices
   - Run `python modules/listener.py` to test

2. **Wake word not detected**
   - Verify Picovoice access key
   - Check microphone quality
   - Adjust sensitivity settings

3. **Speech recognition errors**
   - Ensure internet connection
   - Check microphone levels
   - Try recalibrating: `listener.recalibrate()`

4. **TTS not working**
   - Check system audio
   - Verify voice settings
   - Run `python modules/speaker.py` to test

### Debug Mode

Enable detailed logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Picovoice** for wake word detection
- **Google** for speech recognition
- **OpenAI** for language processing
- **ChromaDB** for vector storage
- **PyQt6** for the GUI framework

---

**C.O.R.T.E.X.** - Your intelligent, voice-controlled AI assistant 🤖✨
"# C.O.R.T.E.X." 
