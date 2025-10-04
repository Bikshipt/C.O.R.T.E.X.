"""
C.O.R.T.E.X. Gemini Integration
Free Google Gemini API integration for advanced AI responses
"""

import google.generativeai as genai
import logging
from typing import Optional, List, Dict, Any
import os
from dotenv import load_dotenv

class GeminiModel:
    """
    Google Gemini AI integration for C.O.R.T.E.X.
    Provides free advanced AI responses using Gemini API
    """
    
    def __init__(self, api_key: Optional[str] = None, model: str = "gemini-1.5-flash"):
        """
        Initialize the Gemini model
        
        Args:
            api_key: Gemini API key (loads from .env if not provided)
            model: Gemini model to use
        """
        # Load environment variables
        load_dotenv('config/config.env')
        
        self.api_key = api_key or os.getenv('GEMINI_API_KEY')
        self.model_name = model
        self.logger = logging.getLogger(__name__)
        
        # Initialize Gemini
        if not self.api_key:
            self.logger.warning("Gemini API key not provided. AI features will be limited.")
            self.model = None
        else:
            try:
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel(model)
                self.logger.info(f"Gemini model initialized with {model}")
            except Exception as e:
                self.logger.error(f"Failed to initialize Gemini: {e}")
                self.model = None
        
        # Conversation context
        self.conversation_history: List[Dict[str, str]] = []
        self.max_history = 10  # Keep last 10 exchanges
        
        # System prompt for C.O.R.T.E.X.
        self.system_prompt = """You are C.O.R.T.E.X., a Cognitive Operational Response and Task Execution matrix. 
You are an advanced AI assistant designed to help users with various tasks and provide intelligent responses.

Key characteristics:
- You are helpful, professional, and efficient
- You can assist with system operations, information retrieval, and general tasks
- You have access to system information and can perform various operations
- You maintain context across conversations
- You are proactive in offering assistance when appropriate

Always respond in a clear, concise manner that would be suitable for voice output."""
    
    def get_response(self, user_input: str, context: Optional[List[Dict[str, str]]] = None) -> str:
        """
        Get AI response for user input
        
        Args:
            user_input: User's input text
            context: Optional conversation context
            
        Returns:
            AI response text
        """
        if not self.model:
            return self._fallback_response(user_input)
        
        try:
            # Prepare conversation history
            messages = []
            
            # Add system prompt
            messages.append(f"System: {self.system_prompt}")
            
            # Add context if provided
            if context:
                for exchange in context[-self.max_history:]:
                    messages.append(f"User: {exchange.get('user', '')}")
                    messages.append(f"Assistant: {exchange.get('assistant', '')}")
            
            # Add current conversation history
            for exchange in self.conversation_history[-self.max_history:]:
                messages.append(f"User: {exchange.get('user', '')}")
                messages.append(f"Assistant: {exchange.get('assistant', '')}")
            
            # Add current user input
            messages.append(f"User: {user_input}")
            
            # Create conversation text
            conversation_text = "\n".join(messages)
            
            # Get response from Gemini
            response = self.model.generate_content(conversation_text)
            ai_response = response.text.strip()
            
            # Update conversation history
            self.conversation_history.append({
                "user": user_input,
                "assistant": ai_response
            })
            
            # Keep history manageable
            if len(self.conversation_history) > self.max_history:
                self.conversation_history = self.conversation_history[-self.max_history:]
            
            self.logger.info(f"Generated response for: {user_input[:50]}...")
            return ai_response
            
        except Exception as e:
            self.logger.error(f"Error getting AI response: {e}")
            return self._fallback_response(user_input)
    
    def _fallback_response(self, user_input: str) -> str:
        """Fallback response when AI is not available"""
        fallback_responses = [
            "I understand you're asking about something, but I'm currently unable to process that request with my full capabilities.",
            "I'm sorry, but I'm having trouble accessing my advanced language processing right now.",
            "I can hear you, but I'm not able to provide a detailed response at the moment.",
            "I'm here to help, but I'm currently operating with limited language processing capabilities."
        ]
        
        import random
        return random.choice(fallback_responses)
    
    def analyze_intent(self, user_input: str) -> Dict[str, Any]:
        """
        Analyze user intent using AI
        
        Args:
            user_input: User's input text
            
        Returns:
            Intent analysis results
        """
        if not self.model:
            return {"intent": "unknown", "confidence": 0.0, "entities": []}
        
        try:
            prompt = f"""Analyze the following user input and determine:
1. Primary intent (what the user wants to do)
2. Confidence level (0.0 to 1.0)
3. Key entities (important words/phrases)
4. Suggested action

User input: "{user_input}"

Respond in JSON format:
{{
    "intent": "intent_name",
    "confidence": 0.8,
    "entities": ["entity1", "entity2"],
    "suggested_action": "action_description"
}}"""
            
            response = self.model.generate_content(prompt)
            
            # Parse JSON response
            import json
            result = json.loads(response.text.strip())
            return result
            
        except Exception as e:
            self.logger.error(f"Error analyzing intent: {e}")
            return {"intent": "unknown", "confidence": 0.0, "entities": []}
    
    def generate_suggestions(self, context: str) -> List[str]:
        """
        Generate helpful suggestions based on context
        
        Args:
            context: Current context or situation
            
        Returns:
            List of suggested actions
        """
        if not self.model:
            return ["I'm here to help with various tasks."]
        
        try:
            prompt = f"""Based on this context: "{context}"
Generate 3-5 helpful suggestions for what the user might want to do next.
Keep suggestions concise and actionable.

Format as a simple list, one suggestion per line."""
            
            response = self.model.generate_content(prompt)
            suggestions = response.text.strip().split('\n')
            return [s.strip('- ').strip() for s in suggestions if s.strip()]
            
        except Exception as e:
            self.logger.error(f"Error generating suggestions: {e}")
            return ["I'm here to help with various tasks."]
    
    def summarize_conversation(self) -> str:
        """Generate a summary of the current conversation"""
        if not self.conversation_history:
            return "No conversation history available."
        
        if not self.model:
            return f"Conversation has {len(self.conversation_history)} exchanges."
        
        try:
            # Create conversation summary
            conversation_text = ""
            for i, exchange in enumerate(self.conversation_history):
                conversation_text += f"Exchange {i+1}:\n"
                conversation_text += f"User: {exchange.get('user', '')}\n"
                conversation_text += f"Assistant: {exchange.get('assistant', '')}\n\n"
            
            prompt = f"""Summarize this conversation between a user and C.O.R.T.E.X. AI assistant:

{conversation_text}

Provide a concise summary of the main topics discussed and any important information shared."""
            
            response = self.model.generate_content(prompt)
            return response.text.strip()
            
        except Exception as e:
            self.logger.error(f"Error summarizing conversation: {e}")
            return f"Conversation has {len(self.conversation_history)} exchanges."
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
        self.logger.info("Conversation history cleared")
    
    def get_history(self) -> List[Dict[str, str]]:
        """Get current conversation history"""
        return self.conversation_history.copy()
    
    def is_available(self) -> bool:
        """Check if the Gemini model is available"""
        return self.model is not None
    
    def get_model_info(self) -> Dict[str, Any]:
        """Get information about the current model"""
        return {
            "model": self.model_name,
            "available": self.is_available(),
            "history_length": len(self.conversation_history),
            "max_history": self.max_history
        }


# Example usage and testing
if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    
    # Test the Gemini model
    print("Testing C.O.R.T.E.X. Gemini Integration")
    
    gm = GeminiModel()
    print(f"Model info: {gm.get_model_info()}")
    
    if gm.is_available():
        print("Gemini model is available!")
        
        # Test basic conversation
        test_inputs = [
            "Hello, how are you?",
            "What can you help me with?",
            "Tell me about artificial intelligence",
            "How do I check my system performance?"
        ]
        
        for user_input in test_inputs:
            print(f"\nUser: {user_input}")
            response = gm.get_response(user_input)
            print(f"C.O.R.T.E.X.: {response}")
        
        # Test intent analysis
        print(f"\nIntent analysis for 'check my CPU usage':")
        intent_result = gm.analyze_intent("check my CPU usage")
        print(f"Result: {intent_result}")
        
        # Test suggestions
        suggestions = gm.generate_suggestions("user is working on a computer")
        print(f"\nSuggestions: {suggestions}")
        
        # Test conversation summary
        summary = gm.summarize_conversation()
        print(f"\nConversation summary: {summary}")
        
    else:
        print("Gemini model is not available. Make sure to set GEMINI_API_KEY in config/config.env")
    
    print("\nGemini model test completed!")
