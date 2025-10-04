"""
C.O.R.T.E.X. Text-to-Speech Module
Advanced TTS system with multiple voice profiles and cloud integration support
"""

import pyttsx3
import threading
import queue
import time
from typing import Optional, Dict, Any
import logging

class Speaker:
    """
    Advanced Text-to-Speech system for C.O.R.T.E.X.
    Supports multiple voice profiles, rate control, and future cloud TTS integration
    """
    
    def __init__(self, rate: int = 180, volume: float = 0.8):
        """
        Initialize the TTS engine with default settings
        
        Args:
            rate: Speech rate (words per minute)
            volume: Volume level (0.0 to 1.0)
        """
        self.engine = None
        self.rate = rate
        self.volume = volume
        self.is_speaking = False
        self.speech_queue = queue.Queue()
        self.worker_thread = None
        self.logger = logging.getLogger(__name__)
        
        # Voice profiles for different contexts
        self.voice_profiles = {
            'professional': {'rate': 160, 'volume': 0.8},
            'casual': {'rate': 200, 'volume': 0.9},
            'calm': {'rate': 140, 'volume': 0.7},
            'urgent': {'rate': 220, 'volume': 0.95}
        }
        
        self._initialize_engine()
    
    def _initialize_engine(self):
        """Initialize the pyttsx3 engine with error handling"""
        try:
            self.engine = pyttsx3.init()
            
            # Configure voice properties
            self.engine.setProperty('rate', self.rate)
            self.engine.setProperty('volume', self.volume)
            
            # Get available voices
            voices = self.engine.getProperty('voices')
            if voices:
                # Prefer female voices for a more pleasant experience
                for voice in voices:
                    if 'female' in voice.name.lower() or 'zira' in voice.name.lower():
                        self.engine.setProperty('voice', voice.id)
                        break
                else:
                    # Fallback to first available voice
                    self.engine.setProperty('voice', voices[0].id)
            
            self.logger.info("TTS Engine initialized successfully")
            
        except Exception as e:
            self.logger.error(f"Failed to initialize TTS engine: {e}")
            raise
    
    def speak(self, text: str, voice_profile: str = 'professional', 
              interrupt: bool = False) -> None:
        """
        Speak the given text with specified voice profile
        
        Args:
            text: Text to speak
            voice_profile: Voice profile to use ('professional', 'casual', 'calm', 'urgent')
            interrupt: Whether to interrupt current speech
        """
        if not text.strip():
            return
            
        if interrupt and self.is_speaking:
            self.stop_speaking()
        
        # Apply voice profile
        profile = self.voice_profiles.get(voice_profile, self.voice_profiles['professional'])
        self.engine.setProperty('rate', profile['rate'])
        self.engine.setProperty('volume', profile['volume'])
        
        # Queue the speech
        self.speech_queue.put((text, voice_profile))
        
        # Start worker thread if not already running
        if not self.worker_thread or not self.worker_thread.is_alive():
            self.worker_thread = threading.Thread(target=self._speech_worker, daemon=True)
            self.worker_thread.start()
    
    def _speech_worker(self):
        """Background worker to process speech queue"""
        while True:
            try:
                text, profile = self.speech_queue.get(timeout=1)
                if text is None:  # Shutdown signal
                    break
                    
                self.is_speaking = True
                self.engine.say(text)
                self.engine.runAndWait()
                self.is_speaking = False
                self.speech_queue.task_done()
                
            except queue.Empty:
                continue
            except Exception as e:
                self.logger.error(f"Speech error: {e}")
                self.is_speaking = False
    
    def stop_speaking(self):
        """Stop current speech and clear queue"""
        if self.engine:
            self.engine.stop()
        self.is_speaking = False
        
        # Clear the queue
        while not self.speech_queue.empty():
            try:
                self.speech_queue.get_nowait()
            except queue.Empty:
                break
    
    def set_voice_profile(self, profile_name: str, rate: int = None, volume: float = None):
        """
        Update or create a voice profile
        
        Args:
            profile_name: Name of the profile
            rate: Speech rate (optional)
            volume: Volume level (optional)
        """
        if profile_name not in self.voice_profiles:
            self.voice_profiles[profile_name] = {}
        
        if rate is not None:
            self.voice_profiles[profile_name]['rate'] = rate
        if volume is not None:
            self.voice_profiles[profile_name]['volume'] = volume
    
    def get_available_voices(self) -> list:
        """Get list of available system voices"""
        if not self.engine:
            return []
        
        voices = self.engine.getProperty('voices')
        return [{'id': voice.id, 'name': voice.name} for voice in voices] if voices else []
    
    def set_voice(self, voice_id: str) -> bool:
        """
        Set a specific voice by ID
        
        Args:
            voice_id: Voice ID from get_available_voices()
            
        Returns:
            True if successful, False otherwise
        """
        try:
            self.engine.setProperty('voice', voice_id)
            return True
        except Exception as e:
            self.logger.error(f"Failed to set voice {voice_id}: {e}")
            return False
    
    def is_busy(self) -> bool:
        """Check if the speaker is currently speaking"""
        return self.is_speaking
    
    def shutdown(self):
        """Clean shutdown of the TTS system"""
        self.stop_speaking()
        if self.worker_thread and self.worker_thread.is_alive():
            self.speech_queue.put((None, None))  # Shutdown signal
            self.worker_thread.join(timeout=2)


# Example usage and testing
if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(level=logging.INFO)
    
    # Test the speaker
    speaker = Speaker()
    
    print("Testing C.O.R.T.E.X. Speaker Module")
    print("Available voices:")
    for voice in speaker.get_available_voices():
        print(f"  - {voice['name']} (ID: {voice['id']})")
    
    # Test different voice profiles
    test_phrases = [
        ("Hello, I am C.O.R.T.E.X., your Cognitive Operational Response and Task Execution matrix.", "professional"),
        ("Hey there! How can I help you today?", "casual"),
        ("Please remain calm. I'm here to assist you.", "calm"),
        ("Warning! System alert detected!", "urgent")
    ]
    
    for text, profile in test_phrases:
        print(f"\nSpeaking with {profile} profile: {text}")
        speaker.speak(text, profile)
        time.sleep(2)  # Wait between phrases
    
    speaker.shutdown()
    print("\nSpeaker test completed!")
