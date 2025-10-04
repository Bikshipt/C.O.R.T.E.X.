"""
C.O.R.T.E.X. - Cognitive Operational Response & Task Execution Matrix
Main application file integrating all core modules
"""

import os
import sys
import time
import logging
import threading
from typing import Optional
from datetime import datetime
from dotenv import load_dotenv

# Add modules directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'modules'))

from speaker import Speaker
from listener import Listener
from wake_word import WakeWordDetector
from command_processor import CommandProcessor
from language_model import LanguageModel
from gemini_model import GeminiModel
from memory import MemoryManager
from system_control import SystemController


class CORTEX:
    """
    Main C.O.R.T.E.X. AI Assistant Class
    Orchestrates all components for seamless voice interaction
    """

    def __init__(self):
        """Initialize C.O.R.T.E.X. with all core components"""
        # Load configuration
        load_dotenv('config/config.env')

        # Setup logging
        self._setup_logging()
        self.logger = logging.getLogger(__name__)

        # Initialize core components
        self.speaker = Speaker()
        self.listener = Listener()
        self.wake_detector = None
        
        # Initialize advanced components
        self.command_processor = CommandProcessor()
        self.language_model = LanguageModel()
        self.gemini_model = GeminiModel()  # Free AI alternative
        self.memory = MemoryManager()
        self.system_controller = SystemController()
        
        # State management
        self.is_active = False
        self.is_running = False
        
        # Initialize wake word detector
        self._initialize_wake_detector()

        self.logger.info("C.O.R.T.E.X. initialized successfully")

    def _setup_logging(self):
        """Configure logging system"""
        log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        logging.basicConfig(
            level=logging.INFO,
            format=log_format,
            handlers=[
                logging.FileHandler('cortex.log'),
                logging.StreamHandler(sys.stdout),
            ],
        )

    def _initialize_wake_detector(self):
        """Initialize wake word detector with error handling"""
        try:
            self.wake_detector = WakeWordDetector()
            self.logger.info("Wake word detector initialized")
        except Exception as e:
            self.logger.error(f"Failed to initialize wake word detector: {e}")
            self.logger.warning(
                "C.O.R.T.E.X. will run without wake word detection"
            )
            self.wake_detector = None

    def _on_wake_word_detected(self):
        """Handle wake word detection"""
        if self.is_active:
            return  # Already active

        self.logger.info("Wake word detected - activating C.O.R.T.E.X.")
        self.is_active = True

        # Play activation sound (if available)
        self._play_activation_sound()

        # Greet user
        self.speaker.speak(
            "Hello! I'm C.O.R.T.E.X., your Cognitive Operational Response and Task Execution matrix. How can I assist you today?",
            "professional",
        )

        # Start listening for commands
        self._listen_for_commands()

    def _play_activation_sound(self):
        """Play activation sound effect"""
        try:
            # Try to play activation sound if it exists
            activation_sound = "assets/activate.wav"
            if os.path.exists(activation_sound):
                import pygame

                pygame.mixer.init()
                pygame.mixer.music.load(activation_sound)
                pygame.mixer.music.play()
        except Exception as e:
            self.logger.warning(f"Could not play activation sound: {e}")

    def _listen_for_commands(self):
        """Listen for user commands after wake word detection"""
        self.logger.info("Listening for commands...")

        # Listen for speech
        command = self.listener.listen_once(timeout=10.0)

        if command:
            self.logger.info(f"Command received: {command}")
            self._process_command(command)
        else:
            self.logger.info("No command received, returning to sleep")
            self.speaker.speak("I didn't catch that. Please try again.", "casual")

        # Deactivate after processing
        self.is_active = False

    def _process_command(self, command: str):
        """Process user command and generate response using advanced AI"""
        self.logger.info(f"Processing command: {command}")
        
        # Store the interaction in memory
        interaction_id = self.memory.store_interaction(command, "", {"timestamp": datetime.now().isoformat()})
        
        # Try command processor first
        processor_result = self.command_processor.process_command(command)
        
        if processor_result['success'] and processor_result['confidence'] > 0.5:
            # Use command processor response
            response = processor_result['response']
            voice_profile = self._get_voice_profile_for_intent(processor_result['intent'])
        else:
            # Use AI model for advanced processing (prefer free Gemini)
            if self.gemini_model.is_available():
                # Get relevant context from memory
                context = self.memory.retrieve_context(command, top_k=3)
                context_text = "\n".join([item['content'] for item in context])
                
                # Create enhanced prompt with context
                enhanced_command = f"Context: {context_text}\n\nUser: {command}"
                response = self.gemini_model.get_response(enhanced_command)
                voice_profile = "professional"
            elif self.language_model.is_available():
                # Fallback to OpenAI if Gemini not available
                context = self.memory.retrieve_context(command, top_k=3)
                context_text = "\n".join([item['content'] for item in context])
                enhanced_command = f"Context: {context_text}\n\nUser: {command}"
                response = self.language_model.get_response(enhanced_command)
                voice_profile = "professional"
            else:
                # Fallback to basic response
                response = "I understand you said something, but I'm not sure how to help with that yet. I'm still learning and expanding my capabilities."
                voice_profile = "casual"
        
        # Update memory with the response
        if interaction_id:
            # Update the stored interaction with the response
            self.memory.store_interaction(command, response, {"timestamp": datetime.now().isoformat()})
        
        # Check for special commands
        if any(word in command.lower() for word in ['goodbye', 'bye', 'exit', 'quit']):
            self.is_running = False
        
        # Speak the response
        self.speaker.speak(response, voice_profile)
        self.logger.info(f"Response: {response}")
    
    def _get_voice_profile_for_intent(self, intent: str) -> str:
        """Get appropriate voice profile for intent"""
        voice_profiles = {
            'greeting': 'casual',
            'time': 'professional',
            'date': 'professional',
            'identity': 'professional',
            'system_info': 'professional',
            'weather': 'casual',
            'search': 'professional',
            'help': 'professional',
            'goodbye': 'casual'
        }
        return voice_profiles.get(intent, 'professional')

    def start(self):
        """Start C.O.R.T.E.X. main loop"""
        if self.is_running:
            self.logger.warning("C.O.R.T.E.X. is already running")
            return

        self.is_running = True
        self.logger.info("Starting C.O.R.T.E.X...")

        # Initial greeting
        self.speaker.speak(
            "C.O.R.T.E.X. is now active. Say 'Cortex' to begin.", "professional"
        )

        # Start wake word detection if available
        if self.wake_detector:
            self.wake_detector.start_detection(self._on_wake_word_detected)
            self.logger.info("Wake word detection active")
        else:
            self.logger.warning("Running without wake word detection")
            # Fallback to manual activation
            self._manual_activation_loop()

        # Main loop
        try:
            while self.is_running:
                time.sleep(0.1)
        except KeyboardInterrupt:
            self.logger.info("Shutdown requested by user")
        finally:
            self.shutdown()

    def _manual_activation_loop(self):
        """Manual activation loop when wake word detection is not available"""
        self.logger.info("Manual activation mode - press Enter to activate")

        def manual_activation():
            while self.is_running:
                try:
                    input(
                        "Press Enter to activate C.O.R.T.E.X. (or Ctrl+C to exit): "
                    )
                    if self.is_running:
                        self._on_wake_word_detected()
                except KeyboardInterrupt:
                    self.is_running = False

        # Run manual activation in separate thread
        activation_thread = threading.Thread(
            target=manual_activation, daemon=True
        )
        activation_thread.start()

    def shutdown(self):
        """Clean shutdown of C.O.R.T.E.X."""
        self.logger.info("Shutting down C.O.R.T.E.X...")

        self.is_running = False

        # Stop wake word detection
        if self.wake_detector:
            self.wake_detector.stop_detection()
            self.wake_detector.shutdown()

        # Stop continuous listening
        self.listener.stop_continuous_listening()

        # Shutdown speaker
        self.speaker.shutdown()

        self.logger.info("C.O.R.T.E.X. shutdown complete")


def main():
    """Main entry point for C.O.R.T.E.X."""
    print("🤖 Initializing C.O.R.T.E.X. - Cognitive Operational Response & Task Execution Matrix")
    print("=" * 80)

    try:
        # Create and start C.O.R.T.E.X.
        cortex = CORTEX()
        cortex.start()

    except Exception as e:
        print(f"❌ Failed to start C.O.R.T.E.X.: {e}")
        print("\n💡 Troubleshooting tips:")
        print("1. Make sure all required packages are installed")
        print("2. Check your microphone permissions")
        print("3. Verify your Picovoice access key in config/config.env")
        print("4. Ensure you have an internet connection for speech recognition")

        logging.error(f"C.O.R.T.E.X. startup failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()


