"""
C.O.R.T.E.X. Voice Recognition Module
Robust voice recognition with ambient noise calibration and error handling
"""

import speech_recognition as sr
import pyaudio
import threading
import time
import logging
from typing import Optional, Callable, Dict, Any
import queue

class Listener:
    """
    Advanced voice recognition system for C.O.R.T.E.X.
    Features ambient noise calibration, multiple recognition engines, and robust error handling
    """
    
    def __init__(self, 
                 energy_threshold: int = 300,
                 pause_threshold: float = 0.8,
                 phrase_timeout: float = 0.3,
                 calibration_duration: float = 2.0):
        """
        Initialize the voice recognition system
        
        Args:
            energy_threshold: Minimum energy level for speech detection
            pause_threshold: Seconds of silence before considering speech ended
            phrase_timeout: Maximum seconds to wait for phrase completion
            calibration_duration: Seconds to spend calibrating ambient noise
        """
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Configure recognition parameters
        self.recognizer.energy_threshold = energy_threshold
        self.recognizer.pause_threshold = pause_threshold
        self.recognizer.phrase_timeout = phrase_timeout
        
        self.calibration_duration = calibration_duration
        self.is_calibrated = False
        self.is_listening = False
        self.logger = logging.getLogger(__name__)
        
        # Recognition engines (in order of preference)
        self.recognition_engines = [
            ('google', self._recognize_google),
            ('sphinx', self._recognize_sphinx),
        ]
        
        # Callback for recognized speech
        self.speech_callback: Optional[Callable[[str], None]] = None
        
        # Background listening
        self.listening_thread = None
        self.stop_listening = threading.Event()
        self.audio_queue = queue.Queue()
        
        self._calibrate_microphone()
    
    def _calibrate_microphone(self):
        """Calibrate microphone for ambient noise"""
        try:
            self.logger.info("Calibrating microphone for ambient noise...")
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=self.calibration_duration)
            
            self.is_calibrated = True
            self.logger.info(f"Microphone calibrated. Energy threshold: {self.recognizer.energy_threshold}")
            
        except Exception as e:
            self.logger.error(f"Microphone calibration failed: {e}")
            self.is_calibrated = False
    
    def _recognize_google(self, audio) -> Optional[str]:
        """Recognize speech using Google Speech Recognition"""
        try:
            return self.recognizer.recognize_google(audio, language='en-US')
        except sr.UnknownValueError:
            return None
        except sr.RequestError as e:
            self.logger.warning(f"Google Speech Recognition error: {e}")
            return None
    
    def _recognize_sphinx(self, audio) -> Optional[str]:
        """Recognize speech using PocketSphinx (offline)"""
        try:
            return self.recognizer.recognize_sphinx(audio)
        except sr.UnknownValueError:
            return None
        except sr.RequestError as e:
            self.logger.warning(f"PocketSphinx error: {e}")
            return None
    
    def listen_once(self, timeout: float = 5.0) -> Optional[str]:
        """
        Listen for speech once and return the recognized text
        
        Args:
            timeout: Maximum time to wait for speech
            
        Returns:
            Recognized text or None if no speech detected
        """
        if not self.is_calibrated:
            self.logger.warning("Microphone not calibrated, attempting calibration...")
            self._calibrate_microphone()
        
        try:
            with self.microphone as source:
                self.logger.info("Listening for speech...")
                audio = self.recognizer.listen(source, timeout=timeout)
            
            # Try each recognition engine
            for engine_name, recognize_func in self.recognition_engines:
                try:
                    text = recognize_func(audio)
                    if text:
                        self.logger.info(f"Recognized ({engine_name}): {text}")
                        return text.strip()
                except Exception as e:
                    self.logger.warning(f"Recognition engine {engine_name} failed: {e}")
                    continue
            
            self.logger.warning("No speech recognized")
            return None
            
        except sr.WaitTimeoutError:
            self.logger.info("Listening timeout - no speech detected")
            return None
        except Exception as e:
            self.logger.error(f"Listening error: {e}")
            return None
    
    def start_continuous_listening(self, callback: Callable[[str], None]):
        """
        Start continuous listening in background thread
        
        Args:
            callback: Function to call when speech is recognized
        """
        if self.is_listening:
            self.logger.warning("Already listening continuously")
            return
        
        self.speech_callback = callback
        self.is_listening = True
        self.stop_listening.clear()
        
        self.listening_thread = threading.Thread(target=self._continuous_listening_worker, daemon=True)
        self.listening_thread.start()
        self.logger.info("Started continuous listening")
    
    def stop_continuous_listening(self):
        """Stop continuous listening"""
        if not self.is_listening:
            return
        
        self.is_listening = False
        self.stop_listening.set()
        
        if self.listening_thread and self.listening_thread.is_alive():
            self.listening_thread.join(timeout=2)
        
        self.logger.info("Stopped continuous listening")
    
    def _continuous_listening_worker(self):
        """Background worker for continuous listening"""
        while not self.stop_listening.is_set():
            try:
                # Listen for a short duration
                with self.microphone as source:
                    audio = self.recognizer.listen(source, timeout=1.0, phrase_time_limit=3.0)
                
                # Try to recognize speech
                for engine_name, recognize_func in self.recognition_engines:
                    try:
                        text = recognize_func(audio)
                        if text and self.speech_callback:
                            self.speech_callback(text.strip())
                            break
                    except Exception as e:
                        continue
                        
            except sr.WaitTimeoutError:
                # No speech detected, continue listening
                continue
            except Exception as e:
                self.logger.error(f"Continuous listening error: {e}")
                time.sleep(0.1)
    
    def recalibrate(self):
        """Recalibrate microphone for current ambient noise"""
        self.logger.info("Recalibrating microphone...")
        self._calibrate_microphone()
    
    def set_energy_threshold(self, threshold: int):
        """Set the energy threshold for speech detection"""
        self.recognizer.energy_threshold = threshold
        self.logger.info(f"Energy threshold set to {threshold}")
    
    def get_audio_devices(self) -> list:
        """Get list of available audio input devices"""
        try:
            p = pyaudio.PyAudio()
            devices = []
            
            for i in range(p.get_device_count()):
                info = p.get_device_info_by_index(i)
                if info['maxInputChannels'] > 0:  # Input device
                    devices.append({
                        'index': i,
                        'name': info['name'],
                        'channels': info['maxInputChannels']
                    })
            
            p.terminate()
            return devices
            
        except Exception as e:
            self.logger.error(f"Failed to get audio devices: {e}")
            return []
    
    def set_microphone(self, device_index: int) -> bool:
        """
        Set specific microphone device
        
        Args:
            device_index: Index of the microphone device
            
        Returns:
            True if successful, False otherwise
        """
        try:
            self.microphone = sr.Microphone(device_index=device_index)
            self._calibrate_microphone()
            return True
        except Exception as e:
            self.logger.error(f"Failed to set microphone {device_index}: {e}")
            return False
    
    def is_calibrated_properly(self) -> bool:
        """Check if microphone is properly calibrated"""
        return self.is_calibrated
    
    def get_current_settings(self) -> Dict[str, Any]:
        """Get current recognition settings"""
        return {
            'energy_threshold': self.recognizer.energy_threshold,
            'pause_threshold': self.recognizer.pause_threshold,
            'phrase_timeout': self.recognizer.phrase_timeout,
            'is_calibrated': self.is_calibrated,
            'is_listening': self.is_listening
        }


# Example usage and testing
if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    
    # Test the listener
    listener = Listener()
    
    print("Testing C.O.R.T.E.X. Listener Module")
    print(f"Calibration status: {listener.is_calibrated_properly()}")
    print(f"Current settings: {listener.get_current_settings()}")
    
    # Test audio devices
    devices = listener.get_audio_devices()
    print(f"\nAvailable audio devices ({len(devices)}):")
    for device in devices:
        print(f"  {device['index']}: {device['name']} ({device['channels']} channels)")
    
    # Test single listening
    print("\nListening for speech (5 second timeout)...")
    text = listener.listen_once(timeout=5.0)
    if text:
        print(f"Recognized: {text}")
    else:
        print("No speech recognized")
    
    # Test continuous listening
    def speech_callback(text):
        print(f"Continuous recognition: {text}")
    
    print("\nStarting continuous listening (press Ctrl+C to stop)...")
    try:
        listener.start_continuous_listening(speech_callback)
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping continuous listening...")
        listener.stop_continuous_listening()
    
    print("Listener test completed!")
