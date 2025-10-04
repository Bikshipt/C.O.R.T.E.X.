"""
C.O.R.T.E.X. Memory System
Long-term memory using ChromaDB for contextual conversations and learning
"""

import chromadb
import logging
from typing import List, Dict, Any, Optional
import json
import os
from datetime import datetime

class MemoryManager:
    """
    Advanced memory system for C.O.R.T.E.X.
    Provides persistent storage and retrieval of conversation context and user preferences
    """
    
    def __init__(self, db_path: str = "config/cortex_memory.db"):
        """
        Initialize the memory system
        
        Args:
            db_path: Path to the ChromaDB database
        """
        self.db_path = db_path
        self.logger = logging.getLogger(__name__)
        
        # Ensure directory exists
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        
        try:
            # Initialize ChromaDB client
            self.client = chromadb.PersistentClient(path=db_path)
            
            # Create or get collections
            self.conversations = self.client.get_or_create_collection(
                name="conversations",
                metadata={"description": "Conversation history and context"}
            )
            
            self.user_preferences = self.client.get_or_create_collection(
                name="user_preferences", 
                metadata={"description": "User preferences and learned behaviors"}
            )
            
            self.knowledge_base = self.client.get_or_create_collection(
                name="knowledge_base",
                metadata={"description": "General knowledge and facts"}
            )
            
            self.logger.info("Memory system initialized successfully")
            
        except Exception as e:
            self.logger.error(f"Failed to initialize memory system: {e}")
            raise
    
    def store_interaction(self, user_input: str, ai_response: str, 
                         context: Optional[Dict[str, Any]] = None) -> str:
        """
        Store a conversation interaction
        
        Args:
            user_input: User's input
            ai_response: AI's response
            context: Optional context information
            
        Returns:
            Interaction ID
        """
        try:
            # Create interaction data
            interaction_id = f"interaction_{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}"
            
            # Prepare metadata
            metadata = {
                "timestamp": datetime.now().isoformat(),
                "user_input": user_input,
                "ai_response": ai_response,
                "context": json.dumps(context) if context else None
            }
            
            # Store in conversations collection
            self.conversations.add(
                documents=[f"User: {user_input}\nAssistant: {ai_response}"],
                metadatas=[metadata],
                ids=[interaction_id]
            )
            
            self.logger.info(f"Stored interaction: {interaction_id}")
            return interaction_id
            
        except Exception as e:
            self.logger.error(f"Failed to store interaction: {e}")
            return None
    
    def retrieve_context(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """
        Retrieve relevant conversation context
        
        Args:
            query: Search query
            top_k: Number of results to return
            
        Returns:
            List of relevant interactions
        """
        try:
            # Search for relevant conversations
            results = self.conversations.query(
                query_texts=[query],
                n_results=top_k
            )
            
            context_items = []
            if results['documents'] and results['documents'][0]:
                for i, doc in enumerate(results['documents'][0]):
                    context_items.append({
                        'content': doc,
                        'metadata': results['metadatas'][0][i] if results['metadatas'] else {},
                        'distance': results['distances'][0][i] if results['distances'] else 0.0
                    })
            
            self.logger.info(f"Retrieved {len(context_items)} context items for query: {query[:50]}...")
            return context_items
            
        except Exception as e:
            self.logger.error(f"Failed to retrieve context: {e}")
            return []
    
    def store_user_preference(self, preference_type: str, preference_data: Dict[str, Any]) -> bool:
        """
        Store user preference
        
        Args:
            preference_type: Type of preference (e.g., 'voice_settings', 'favorite_topics')
            preference_data: Preference data
            
        Returns:
            True if successful
        """
        try:
            preference_id = f"preference_{preference_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            
            metadata = {
                "type": preference_type,
                "timestamp": datetime.now().isoformat(),
                "data": json.dumps(preference_data)
            }
            
            self.user_preferences.add(
                documents=[f"User preference: {preference_type}"],
                metadatas=[metadata],
                ids=[preference_id]
            )
            
            self.logger.info(f"Stored user preference: {preference_type}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to store user preference: {e}")
            return False
    
    def get_user_preferences(self, preference_type: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Get user preferences
        
        Args:
            preference_type: Specific preference type to retrieve
            
        Returns:
            List of user preferences
        """
        try:
            if preference_type:
                # Get specific preference type
                results = self.user_preferences.get(
                    where={"type": preference_type}
                )
            else:
                # Get all preferences
                results = self.user_preferences.get()
            
            preferences = []
            if results['metadatas']:
                for i, metadata in enumerate(results['metadatas']):
                    preferences.append({
                        'id': results['ids'][i],
                        'metadata': metadata,
                        'data': json.loads(metadata.get('data', '{}'))
                    })
            
            return preferences
            
        except Exception as e:
            self.logger.error(f"Failed to get user preferences: {e}")
            return []
    
    def store_knowledge(self, topic: str, knowledge: str, source: Optional[str] = None) -> bool:
        """
        Store knowledge in the knowledge base
        
        Args:
            topic: Knowledge topic
            knowledge: Knowledge content
            source: Source of the knowledge
            
        Returns:
            True if successful
        """
        try:
            knowledge_id = f"knowledge_{topic}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            
            metadata = {
                "topic": topic,
                "source": source or "user_input",
                "timestamp": datetime.now().isoformat()
            }
            
            self.knowledge_base.add(
                documents=[knowledge],
                metadatas=[metadata],
                ids=[knowledge_id]
            )
            
            self.logger.info(f"Stored knowledge: {topic}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to store knowledge: {e}")
            return False
    
    def search_knowledge(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Search knowledge base
        
        Args:
            query: Search query
            top_k: Number of results to return
            
        Returns:
            List of relevant knowledge items
        """
        try:
            results = self.knowledge_base.query(
                query_texts=[query],
                n_results=top_k
            )
            
            knowledge_items = []
            if results['documents'] and results['documents'][0]:
                for i, doc in enumerate(results['documents'][0]):
                    knowledge_items.append({
                        'content': doc,
                        'metadata': results['metadatas'][0][i] if results['metadatas'] else {},
                        'distance': results['distances'][0][i] if results['distances'] else 0.0
                    })
            
            return knowledge_items
            
        except Exception as e:
            self.logger.error(f"Failed to search knowledge: {e}")
            return []
    
    def get_conversation_summary(self, days: int = 7) -> Dict[str, Any]:
        """
        Get conversation summary for the last N days
        
        Args:
            days: Number of days to summarize
            
        Returns:
            Conversation summary
        """
        try:
            # Get all conversations
            results = self.conversations.get()
            
            if not results['metadatas']:
                return {"total_interactions": 0, "recent_topics": []}
            
            # Filter by date
            cutoff_date = datetime.now().timestamp() - (days * 24 * 60 * 60)
            recent_interactions = []
            
            for i, metadata in enumerate(results['metadatas']):
                timestamp = datetime.fromisoformat(metadata['timestamp']).timestamp()
                if timestamp >= cutoff_date:
                    recent_interactions.append({
                        'user_input': metadata['user_input'],
                        'ai_response': metadata['ai_response'],
                        'timestamp': metadata['timestamp']
                    })
            
            # Analyze topics (simple keyword extraction)
            topics = []
            for interaction in recent_interactions:
                # Simple topic extraction - could be enhanced with NLP
                words = interaction['user_input'].lower().split()
                topics.extend([word for word in words if len(word) > 4])
            
            # Count topic frequency
            topic_counts = {}
            for topic in topics:
                topic_counts[topic] = topic_counts.get(topic, 0) + 1
            
            # Get top topics
            top_topics = sorted(topic_counts.items(), key=lambda x: x[1], reverse=True)[:10]
            
            return {
                "total_interactions": len(recent_interactions),
                "recent_topics": [topic for topic, count in top_topics],
                "interactions": recent_interactions[-10:]  # Last 10 interactions
            }
            
        except Exception as e:
            self.logger.error(f"Failed to get conversation summary: {e}")
            return {"total_interactions": 0, "recent_topics": []}
    
    def clear_memory(self, collection: Optional[str] = None):
        """
        Clear memory data
        
        Args:
            collection: Specific collection to clear (None for all)
        """
        try:
            if collection == "conversations" or collection is None:
                self.conversations.delete()
                self.logger.info("Cleared conversation history")
            
            if collection == "user_preferences" or collection is None:
                self.user_preferences.delete()
                self.logger.info("Cleared user preferences")
            
            if collection == "knowledge_base" or collection is None:
                self.knowledge_base.delete()
                self.logger.info("Cleared knowledge base")
                
        except Exception as e:
            self.logger.error(f"Failed to clear memory: {e}")
    
    def get_memory_stats(self) -> Dict[str, Any]:
        """Get memory system statistics"""
        try:
            conversations_count = self.conversations.count()
            preferences_count = self.user_preferences.count()
            knowledge_count = self.knowledge_base.count()
            
            return {
                "conversations": conversations_count,
                "user_preferences": preferences_count,
                "knowledge_base": knowledge_count,
                "total_items": conversations_count + preferences_count + knowledge_count
            }
            
        except Exception as e:
            self.logger.error(f"Failed to get memory stats: {e}")
            return {"error": str(e)}


# Example usage and testing
if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    
    # Test the memory system
    print("Testing C.O.R.T.E.X. Memory System")
    
    try:
        memory = MemoryManager()
        
        # Test storing interactions
        print("\nStoring sample interactions...")
        memory.store_interaction(
            "What's the weather like?", 
            "I don't have access to weather data yet, but I can help you find it online.",
            {"location": "unknown", "intent": "weather"}
        )
        
        memory.store_interaction(
            "Tell me about artificial intelligence",
            "Artificial intelligence is a broad field of computer science focused on creating systems that can perform tasks typically requiring human intelligence.",
            {"topic": "AI", "intent": "education"}
        )
        
        # Test retrieving context
        print("\nRetrieving context for 'weather'...")
        context = memory.retrieve_context("weather", top_k=2)
        for item in context:
            print(f"Context: {item['content'][:100]}...")
        
        # Test storing preferences
        print("\nStoring user preferences...")
        memory.store_user_preference("voice_settings", {
            "rate": 180,
            "volume": 0.8,
            "voice": "professional"
        })
        
        # Test storing knowledge
        print("\nStoring knowledge...")
        memory.store_knowledge(
            "Python programming",
            "Python is a high-level programming language known for its simplicity and readability.",
            "general_knowledge"
        )
        
        # Test searching knowledge
        print("\nSearching knowledge base...")
        knowledge = memory.search_knowledge("programming", top_k=2)
        for item in knowledge:
            print(f"Knowledge: {item['content'][:100]}...")
        
        # Test conversation summary
        print("\nGetting conversation summary...")
        summary = memory.get_conversation_summary(days=1)
        print(f"Summary: {summary}")
        
        # Test memory stats
        print("\nMemory statistics:")
        stats = memory.get_memory_stats()
        print(f"Stats: {stats}")
        
        print("\nMemory system test completed!")
        
    except Exception as e:
        print(f"Memory system test failed: {e}")
