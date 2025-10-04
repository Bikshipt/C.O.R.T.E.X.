"""
C.O.R.T.E.X. Command Processing Module
Advanced intent-based command processing with extensible plugin system
"""

import re
import logging
import importlib
import os
from typing import Dict, List, Optional, Callable, Any
from datetime import datetime
import requests
import psutil

class CommandProcessor:
    """
    Advanced command processing system for C.O.R.T.E.X.
    Features intent recognition, plugin system, and extensible command handling
    """
    
    def __init__(self):
        """Initialize the command processor with built-in intents"""
        self.logger = logging.getLogger(__name__)
        
        # Built-in intents and their handlers
        self.intents = {
            'greeting': {
                'patterns': [r'\b(hello|hi|hey|good morning|good afternoon|good evening)\b'],
                'handler': self._handle_greeting,
                'description': 'Greet the user'
            },
            'time': {
                'patterns': [r'\b(what time|current time|time now|tell me the time)\b'],
                'handler': self._handle_time,
                'description': 'Get current time'
            },
            'date': {
                'patterns': [r'\b(what date|today\'s date|current date|what day)\b'],
                'handler': self._handle_date,
                'description': 'Get current date'
            },
            'identity': {
                'patterns': [r'\b(who are you|what are you|tell me about yourself)\b'],
                'handler': self._handle_identity,
                'description': 'Identify C.O.R.T.E.X.'
            },
            'system_info': {
                'patterns': [r'\b(system info|computer status|system status|cpu|memory|disk)\b'],
                'handler': self._handle_system_info,
                'description': 'Get system information'
            },
            'weather': {
                'patterns': [r'\b(weather|temperature|forecast|rain|sunny)\b'],
                'handler': self._handle_weather,
                'description': 'Get weather information'
            },
            'search': {
                'patterns': [r'\b(search|find|look up|google)\b'],
                'handler': self._handle_search,
                'description': 'Search the web'
            },
            'help': {
                'patterns': [r'\b(help|what can you do|capabilities|commands)\b'],
                'handler': self._handle_help,
                'description': 'Show available commands'
            },
            'goodbye': {
                'patterns': [r'\b(goodbye|bye|exit|quit|shutdown)\b'],
                'handler': self._handle_goodbye,
                'description': 'End conversation'
            }
        }
        
        # Load plugins from plugins directory
        self._load_plugins()
        
        self.logger.info(f"Command processor initialized with {len(self.intents)} intents")
    
    def _load_plugins(self):
        """Load command plugins from the plugins directory"""
        plugins_dir = "plugins"
        if not os.path.exists(plugins_dir):
            os.makedirs(plugins_dir, exist_ok=True)
            return
        
        for filename in os.listdir(plugins_dir):
            if filename.endswith('.py') and not filename.startswith('_'):
                plugin_name = filename[:-3]
                try:
                    # Import plugin module
                    spec = importlib.util.spec_from_file_location(
                        plugin_name, 
                        os.path.join(plugins_dir, filename)
                    )
                    plugin_module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(plugin_module)
                    
                    # Register plugin intents
                    if hasattr(plugin_module, 'register_intents'):
                        plugin_intents = plugin_module.register_intents()
                        self.intents.update(plugin_intents)
                        self.logger.info(f"Loaded plugin: {plugin_name}")
                        
                except Exception as e:
                    self.logger.error(f"Failed to load plugin {plugin_name}: {e}")
    
    def process_command(self, command: str) -> Dict[str, Any]:
        """
        Process a command and return response data
        
        Args:
            command: User command text
            
        Returns:
            Dictionary with response data
        """
        command_lower = command.lower()
        
        # Find matching intent
        matched_intent = None
        confidence = 0.0
        
        for intent_name, intent_data in self.intents.items():
            for pattern in intent_data['patterns']:
                if re.search(pattern, command_lower, re.IGNORECASE):
                    matched_intent = intent_name
                    confidence = 0.8  # Basic confidence score
                    break
            if matched_intent:
                break
        
        if matched_intent:
            self.logger.info(f"Matched intent: {matched_intent} (confidence: {confidence})")
            try:
                response = self.intents[matched_intent]['handler'](command)
                return {
                    'intent': matched_intent,
                    'confidence': confidence,
                    'response': response,
                    'success': True
                }
            except Exception as e:
                self.logger.error(f"Error processing intent {matched_intent}: {e}")
                return {
                    'intent': matched_intent,
                    'confidence': confidence,
                    'response': "I encountered an error processing that request.",
                    'success': False,
                    'error': str(e)
                }
        else:
            # No intent matched - return generic response
            return {
                'intent': 'unknown',
                'confidence': 0.0,
                'response': "I'm not sure how to help with that. Try asking for help to see what I can do.",
                'success': False
            }
    
    def _handle_greeting(self, command: str) -> str:
        """Handle greeting commands"""
        greetings = [
            "Hello! I'm C.O.R.T.E.X., your Cognitive Operational Response and Task Execution matrix.",
            "Hi there! How can I assist you today?",
            "Good to see you! I'm here to help with whatever you need.",
            "Hello! I'm ready to assist you with various tasks."
        ]
        import random
        return random.choice(greetings)
    
    def _handle_time(self, command: str) -> str:
        """Handle time requests"""
        now = datetime.now()
        time_str = now.strftime("%I:%M %p")
        return f"The current time is {time_str}"
    
    def _handle_date(self, command: str) -> str:
        """Handle date requests"""
        now = datetime.now()
        date_str = now.strftime("%A, %B %d, %Y")
        return f"Today is {date_str}"
    
    def _handle_identity(self, command: str) -> str:
        """Handle identity questions"""
        return ("I am C.O.R.T.E.X., a Cognitive Operational Response and Task Execution matrix. "
                "I'm your AI assistant designed to help with various tasks, provide intelligent responses, "
                "and assist with system operations. I'm constantly learning and expanding my capabilities.")
    
    def _handle_system_info(self, command: str) -> str:
        """Handle system information requests"""
        try:
            # Get system information
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            info = f"System Status:\n"
            info += f"CPU Usage: {cpu_percent}%\n"
            info += f"Memory: {memory.percent}% used ({memory.used // (1024**3)}GB / {memory.total // (1024**3)}GB)\n"
            info += f"Disk: {disk.percent}% used ({disk.used // (1024**3)}GB / {disk.total // (1024**3)}GB)"
            
            return info
        except Exception as e:
            return f"Unable to retrieve system information: {str(e)}"
    
    def _handle_weather(self, command: str) -> str:
        """Handle weather requests"""
        # This would integrate with a weather API
        return "Weather information is not yet implemented. This feature will be added in a future update."
    
    def _handle_search(self, command: str) -> str:
        """Handle web search requests"""
        # Extract search query
        search_query = command.replace('search', '').replace('find', '').replace('look up', '').strip()
        if not search_query:
            return "What would you like me to search for?"
        
        return f"I would search for '{search_query}' but web search is not yet implemented. This feature will be added soon."
    
    def _handle_help(self, command: str) -> str:
        """Handle help requests"""
        help_text = "I can help you with:\n"
        for intent_name, intent_data in self.intents.items():
            if intent_name != 'help':  # Don't include help in help
                help_text += f"• {intent_data['description']}\n"
        
        help_text += "\nJust speak naturally and I'll understand what you need!"
        return help_text
    
    def _handle_goodbye(self, command: str) -> str:
        """Handle goodbye commands"""
        goodbyes = [
            "Goodbye! I'll be here whenever you need assistance.",
            "See you later! Just say 'Cortex' to wake me up again.",
            "Take care! I'm always here to help.",
            "Farewell! I'll be ready for your next request."
        ]
        import random
        return random.choice(goodbyes)
    
    def add_intent(self, name: str, patterns: List[str], handler: Callable, description: str = ""):
        """
        Add a new intent to the processor
        
        Args:
            name: Intent name
            patterns: List of regex patterns to match
            handler: Function to handle the intent
            description: Description of the intent
        """
        self.intents[name] = {
            'patterns': patterns,
            'handler': handler,
            'description': description
        }
        self.logger.info(f"Added intent: {name}")
    
    def get_available_intents(self) -> Dict[str, str]:
        """Get list of available intents and their descriptions"""
        return {name: data['description'] for name, data in self.intents.items()}
    
    def get_intent_confidence(self, command: str, intent_name: str) -> float:
        """
        Calculate confidence score for a specific intent
        
        Args:
            command: User command
            intent_name: Name of the intent to check
            
        Returns:
            Confidence score (0.0 to 1.0)
        """
        if intent_name not in self.intents:
            return 0.0
        
        command_lower = command.lower()
        patterns = self.intents[intent_name]['patterns']
        
        max_confidence = 0.0
        for pattern in patterns:
            match = re.search(pattern, command_lower, re.IGNORECASE)
            if match:
                # Calculate confidence based on match length vs command length
                confidence = len(match.group()) / len(command_lower)
                max_confidence = max(max_confidence, confidence)
        
        return min(max_confidence, 1.0)


# Example plugin structure
def create_example_plugin():
    """Create an example plugin file"""
    plugin_content = '''"""
Example C.O.R.T.E.X. Plugin
This demonstrates how to create custom command handlers
"""

def register_intents():
    """Register custom intents for this plugin"""
    return {
        'joke': {
            'patterns': [r'\\b(tell me a joke|joke|funny)\\b'],
            'handler': _handle_joke,
            'description': 'Tell a joke'
        },
        'quote': {
            'patterns': [r'\\b(inspirational quote|motivational quote|quote)\\b'],
            'handler': _handle_quote,
            'description': 'Share an inspirational quote'
        }
    }

def _handle_joke(command):
    """Handle joke requests"""
    jokes = [
        "Why don't scientists trust atoms? Because they make up everything!",
        "Why did the scarecrow win an award? He was outstanding in his field!",
        "What do you call a fake noodle? An impasta!"
    ]
    import random
    return random.choice(jokes)

def _handle_quote(command):
    """Handle quote requests"""
    quotes = [
        "The only way to do great work is to love what you do. - Steve Jobs",
        "Innovation distinguishes between a leader and a follower. - Steve Jobs",
        "Life is what happens to you while you're busy making other plans. - John Lennon"
    ]
    import random
    return random.choice(quotes)
'''
    
    os.makedirs("plugins", exist_ok=True)
    with open("plugins/example_plugin.py", "w") as f:
        f.write(plugin_content)


# Example usage and testing
if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    
    # Test the command processor
    processor = CommandProcessor()
    
    print("Testing C.O.R.T.E.X. Command Processor")
    print(f"Available intents: {len(processor.intents)}")
    
    # Test various commands
    test_commands = [
        "Hello there!",
        "What time is it?",
        "What's today's date?",
        "Who are you?",
        "Show me system information",
        "Help me",
        "Goodbye"
    ]
    
    for command in test_commands:
        print(f"\nCommand: '{command}'")
        result = processor.process_command(command)
        print(f"Intent: {result['intent']}")
        print(f"Confidence: {result['confidence']}")
        print(f"Response: {result['response']}")
    
    # Create example plugin
    create_example_plugin()
    print("\nExample plugin created in plugins/example_plugin.py")
    
    print("\nCommand processor test completed!")
