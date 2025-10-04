# 🆓 C.O.R.T.E.X. - 100% FREE Setup Guide

## 🎯 **Completely Free API Keys**

All these APIs are **100% FREE** for personal use:

### 1. 🎤 **Picovoice (Wake Word Detection)**
- **Cost**: FREE - 3,000 activations/month
- **Get it**: https://console.picovoice.ai/
- **Steps**:
  1. Sign up for free account
  2. Go to "Access Keys" section  
  3. Create new access key
  4. Copy the key (starts with `pv_`)

### 2. 🤖 **Google Gemini (Advanced AI)**
- **Cost**: FREE - Generous usage limits
- **Get it**: https://aistudio.google.com/app/apikey
- **Steps**:
  1. Sign in with Google account
  2. Click "Create API Key"
  3. Copy the key (starts with `AIza`)

### 3. 🌤️ **OpenWeatherMap (Weather)**
- **Cost**: FREE - 1,000 calls/day
- **Get it**: https://openweathermap.org/api
- **Steps**:
  1. Sign up for free account
  2. Go to "API Keys" section
  3. Copy your API key

## ⚙️ **Quick Setup (5 minutes)**

### Step 1: Get Your Free API Keys
1. **Picovoice**: https://console.picovoice.ai/ → Create Access Key
2. **Gemini**: https://aistudio.google.com/app/apikey → Create API Key  
3. **Weather**: https://openweathermap.org/api → Sign up & get key

### Step 2: Configure C.O.R.T.E.X.
Edit `config/config.env`:

```env
# FREE API Keys
PICOVOICE_ACCESS_KEY=pv_your_picovoice_key_here
GEMINI_API_KEY=AIza_your_gemini_key_here
WEATHER_API_KEY=your_weather_key_here

# C.O.R.T.E.X. Settings
WAKE_WORD=Cortex
DEFAULT_VOICE_RATE=180
DEFAULT_VOICE_VOLUME=0.8
```

### Step 3: Run C.O.R.T.E.X.
```bash
# Activate virtual environment
cortex_env\Scripts\activate

# Run C.O.R.T.E.X.
python main.py
```

## 🎉 **What You Get (100% FREE)**

### ✅ **Voice Control**
- Say "Cortex" to activate
- Natural voice commands
- Ambient noise calibration

### ✅ **Advanced AI Responses**
- Google Gemini AI (completely free)
- Contextual conversations
- Memory of past interactions

### ✅ **System Monitoring**
- Real-time CPU/memory/disk stats
- System alerts and recommendations
- Performance analysis

### ✅ **Smart Features**
- Weather information
- Jokes, quotes, stories
- Task management
- System control

### ✅ **Futuristic GUI**
- Animated orb visualization
- Real-time status display
- Beautiful PyQt6 interface

## 🚀 **Usage Examples**

Once configured, try these commands:

**Basic Commands:**
- "Cortex, what time is it?"
- "Cortex, show me system status"
- "Cortex, tell me a joke"

**Advanced Commands:**
- "Cortex, what's the weather like?"
- "Cortex, create a task to call mom"
- "Cortex, analyze my system performance"

## 💡 **Cost Breakdown**

| Service | Cost | Usage Limit |
|---------|------|-------------|
| **Picovoice** | FREE | 3,000 activations/month |
| **Google Gemini** | FREE | Generous daily limits |
| **OpenWeatherMap** | FREE | 1,000 calls/day |
| **Total** | **$0.00** | **Unlimited personal use** |

## 🔧 **Troubleshooting**

### Common Issues:
1. **"Picovoice access key required"** → Add key to config.env
2. **"Gemini API key not provided"** → Add key to config.env  
3. **"Weather API key not configured"** → Add key to config.env
4. **Microphone not working** → Check Windows microphone permissions

### Solutions:
- Always run from `CORTEX_AI` directory
- Activate virtual environment: `cortex_env\Scripts\activate`
- Check microphone permissions in Windows Settings
- Ensure internet connection for AI features

## 🎯 **Why This Setup is Perfect**

- **$0 Cost** - Completely free for personal use
- **No Credit Card** - No payment required
- **Generous Limits** - More than enough for daily use
- **Professional Quality** - Enterprise-grade AI and voice recognition
- **Easy Setup** - 5 minutes to get started

**C.O.R.T.E.X. gives you a $0-cost, professional AI assistant with advanced capabilities!** 🤖✨
