"""
C.O.R.T.E.X. Wake Word Detection Module
Efficient offline wake word detection using Picovoice Porcupine
"""

import pvporcupine
import pyaudio
import threading
import time
import logging
from typing import Optional, Callable
import os
from dotenv import load_dotenv

class WakeWordDetector:
    """
    Wake word detection system for C.O.R.T.E.X.
    Uses Picovoice Porcupine for efficient, offline wake word detection
    """
    
    def __init__(self, 
                 access_key: Optional[str] = None,
                 wake_word: str = "Cortex",
                 sensitivity: float = 0.5):
        """
        Initialize wake word detector
        
        Args:
            access_key: Picovoice access key (loads from .env if not provided)
            wake_word: Wake word to detect (default: "Cortex")
            sensitivity: Detection sensitivity (0.0 to 1.0)
        """
        # Load environment variables
        load_dotenv('config/config.env')
        
        self.access_key = access_key or os.getenv('PICOVOICE_ACCESS_KEY')
        self.wake_word = wake_word
        self.sensitivity = sensitivity
        
        self.porcupine = None
        self.audio = None
        self.stream = None
        
        self.is_detecting = False
        self.detection_thread = None
        self.logger = logging.getLogger(__name__)
        
        # Callback for wake word detection
        self.wake_callback: Optional[Callable[[], None]] = None
        
        # Audio configuration
        self.sample_rate = 16000
        self.frame_length = 512
        self.channels = 1
        
        self._initialize_porcupine()
    
    def _initialize_porcupine(self):
        """Initialize Picovoice Porcupine engine"""
        if not self.access_key:
            self.logger.error("Picovoice access key not provided. Please set PICOVOICE_ACCESS_KEY in config/config.env")
            raise ValueError("Picovoice access key required")
        
        try:
            # Initialize Porcupine with the specified wake word
            self.porcupine = pvporcupine.create(
                access_key=self.access_key,
                keywords=[self.wake_word.lower()],
                sensitivities=[self.sensitivity]
            )
            
            # Initialize PyAudio
            self.audio = pyaudio.PyAudio()
            
            # Open audio stream
            self.stream = self.audio.open(
                rate=self.sample_rate,
                channels=self.channels,
                format=pyaudio.paInt16,
                input=True,
                frames_per_buffer=self.frame_length
            )
            
            self.logger.info(f"Wake word detector initialized for '{self.wake_word}'")
            
        except Exception as e:
            self.logger.error(f"Failed to initialize Porcupine: {e}")
            raise
    
    def start_detection(self, callback: Callable[[], None]):
        """
        Start wake word detection in background thread
        
        Args:
            callback: Function to call when wake word is detected
        """
        if self.is_detecting:
            self.logger.warning("Wake word detection already running")
            return
        
        if not self.porcupine or not self.stream:
            self.logger.error("Porcupine not initialized")
            return
        
        self.wake_callback = callback
        self.is_detecting = True
        
        self.detection_thread = threading.Thread(target=self._detection_worker, daemon=True)
        self.detection_thread.start()
        
        self.logger.info("Wake word detection started")
    
    def stop_detection(self):
        """Stop wake word detection"""
        if not self.is_detecting:
            return
        
        self.is_detecting = False
        
        if self.detection_thread and self.detection_thread.is_alive():
            self.detection_thread.join(timeout=2)
        
        self.logger.info("Wake word detection stopped")
    
    def _detection_worker(self):
        """Background worker for wake word detection"""
        while self.is_detecting:
            try:
                # Read audio frame
                audio_frame = self.stream.read(self.frame_length, exception_on_overflow=False)
                
                # Process frame with Porcupine
                keyword_index = self.porcupine.process(audio_frame)
                
                # Check if wake word was detected
                if keyword_index >= 0:
                    self.logger.info(f"Wake word '{self.wake_word}' detected!")
                    if self.wake_callback:
                        self.wake_callback()
                
            except Exception as e:
                self.logger.error(f"Wake word detection error: {e}")
                time.sleep(0.1)
    
    def set_sensitivity(self, sensitivity: float):
        """
        Update detection sensitivity
        
        Args:
            sensitivity: New sensitivity value (0.0 to 1.0)
        """
        self.sensitivity = max(0.0, min(1.0, sensitivity))
        self.logger.info(f"Wake word sensitivity set to {self.sensitivity}")
    
    def get_available_keywords(self) -> list:
        """Get list of available wake words"""
        return pvporcupine.KEYWORDS
    
    def change_wake_word(self, new_wake_word: str) -> bool:
        """
        Change the wake word (requires reinitialization)
        
        Args:
            new_wake_word: New wake word to detect
            
        Returns:
            True if successful, False otherwise
        """
        if self.is_detecting:
            self.logger.warning("Cannot change wake word while detecting. Stop detection first.")
            return False
        
        try:
            # Clean up current instance
            self._cleanup()
            
            # Update wake word
            self.wake_word = new_wake_word
            
            # Reinitialize
            self._initialize_porcupine()
            
            self.logger.info(f"Wake word changed to '{new_wake_word}'")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to change wake word: {e}")
            return False
    
    def _cleanup(self):
        """Clean up resources"""
        if self.stream:
            self.stream.close()
        if self.audio:
            self.audio.terminate()
        if self.porcupine:
            self.porcupine.delete()
    
    def get_status(self) -> dict:
        """Get current detector status"""
        return {
            'wake_word': self.wake_word,
            'sensitivity': self.sensitivity,
            'is_detecting': self.is_detecting,
            'sample_rate': self.sample_rate,
            'frame_length': self.frame_length
        }
    
    def shutdown(self):
        """Clean shutdown of wake word detector"""
        self.stop_detection()
        self._cleanup()
        self.logger.info("Wake word detector shutdown complete")


# Example usage and testing
if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    
    def wake_word_detected():
        print("🎯 WAKE WORD DETECTED! C.O.R.T.E.X. is ready to assist.")
    
    # Test the wake word detector
    print("Testing C.O.R.T.E.X. Wake Word Detector")
    print("Available keywords:", WakeWordDetector().get_available_keywords()[:10], "...")
    
    try:
        detector = WakeWordDetector()
        print(f"Detector status: {detector.get_status()}")
        
        print(f"\nListening for wake word '{detector.wake_word}'...")
        print("Say 'Cortex' to activate the assistant!")
        print("Press Ctrl+C to stop...")
        
        detector.start_detection(wake_word_detected)
        
        # Keep running until interrupted
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\nStopping wake word detection...")
        detector.stop_detection()
        detector.shutdown()
        print("Wake word detector test completed!")
        
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure to set your PICOVOICE_ACCESS_KEY in config/config.env")
