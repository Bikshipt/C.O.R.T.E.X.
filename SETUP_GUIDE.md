# C.O.R.T.E.X. Setup Guide

## 🔑 API Keys Setup

### 1. Picovoice Access Key (Wake Word Detection)
- **Get your key:** https://console.picovoice.ai/
- **Free tier:** 3,000 activations per month
- **Steps:**
  1. Sign up for free account
  2. Go to "Access Keys" section
  3. Create new access key
  4. Copy the key

### 2. OpenAI API Key (Advanced AI)
- **Get your key:** https://platform.openai.com/api-keys
- **Pricing:** Pay-per-use (very affordable for personal use)
- **Steps:**
  1. Create OpenAI account
  2. Go to API Keys section
  3. Create new secret key
  4. Copy the key

### 3. OpenWeatherMap API Key (Weather)
- **Get your key:** https://openweathermap.org/api
- **Free tier:** 1,000 calls/day
- **Steps:**
  1. Sign up for free account
  2. Go to API keys section
  3. Copy your API key

## ⚙️ Configuration

Edit `config/config.env` and add your keys:

```env
# Picovoice Access Key
PICOVOICE_ACCESS_KEY=pv_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# OpenAI API Key  
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Weather API Key
WEATHER_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

## 🚀 Quick Start

1. **Basic Mode (No API keys needed):**
   ```bash
   python main.py
   ```
   - Press Enter to activate
   - Basic commands work

2. **Full Mode (With API keys):**
   - Add your keys to `config/config.env`
   - Run: `python main.py`
   - Say "Cortex" to activate
   - Advanced AI responses

## 🧪 Testing

Test individual components:
```bash
# Test TTS
python modules/speaker.py

# Test voice recognition  
python modules/listener.py

# Test wake word (needs Picovoice key)
python modules/wake_word.py

# Test command processing
python modules/command_processor.py

# Test language model (needs OpenAI key)
python modules/language_model.py

# Test memory system
python modules/memory.py
```

## 🔧 Troubleshooting

### Common Issues:
1. **"No module named 'pyttsx3'"** - Activate virtual environment
2. **"Picovoice access key required"** - Add key to config.env
3. **"OpenAI API key not provided"** - Add key to config.env
4. **Microphone not working** - Check Windows microphone permissions

### Solutions:
- Always run from `CORTEX_AI` directory
- Activate virtual environment: `cortex_env\Scripts\activate`
- Check microphone permissions in Windows Settings
- Ensure internet connection for speech recognition
