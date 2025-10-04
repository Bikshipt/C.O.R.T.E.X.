"""
C.O.R.T.E.X. Comprehensive Test Suite
Test all components and features
"""

import sys
import os
import time
import logging
from typing import Dict, Any

# Add modules directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'modules'))

def test_imports():
    """Test that all modules can be imported"""
    print("🔍 Testing module imports...")
    
    try:
        from speaker import Speaker
        print("✅ Speaker module imported successfully")
    except Exception as e:
        print(f"❌ Speaker module failed: {e}")
        return False
    
    try:
        from listener import Listener
        print("✅ Listener module imported successfully")
    except Exception as e:
        print(f"❌ Listener module failed: {e}")
        return False
    
    try:
        from wake_word import WakeWordDetector
        print("✅ Wake word module imported successfully")
    except Exception as e:
        print(f"❌ Wake word module failed: {e}")
        return False
    
    try:
        from command_processor import CommandProcessor
        print("✅ Command processor module imported successfully")
    except Exception as e:
        print(f"❌ Command processor module failed: {e}")
        return False
    
    try:
        from language_model import LanguageModel
        print("✅ Language model module imported successfully")
    except Exception as e:
        print(f"❌ Language model module failed: {e}")
        return False
    
    try:
        from memory import MemoryManager
        print("✅ Memory module imported successfully")
    except Exception as e:
        print(f"❌ Memory module failed: {e}")
        return False
    
    try:
        from system_control import SystemController
        print("✅ System control module imported successfully")
    except Exception as e:
        print(f"❌ System control module failed: {e}")
        return False
    
    return True

def test_speaker():
    """Test text-to-speech functionality"""
    print("\\n🔊 Testing Speaker module...")
    
    try:
        from speaker import Speaker
        speaker = Speaker()
        
        # Test voice profiles
        test_phrases = [
            ("Testing professional voice", "professional"),
            ("Testing casual voice", "casual"),
            ("Testing calm voice", "calm"),
            ("Testing urgent voice", "urgent")
        ]
        
        for text, profile in test_phrases:
            print(f"  Speaking: {text} ({profile})")
            speaker.speak(text, profile)
            time.sleep(1)
        
        speaker.shutdown()
        print("✅ Speaker module test completed")
        return True
        
    except Exception as e:
        print(f"❌ Speaker module test failed: {e}")
        return False

def test_listener():
    """Test voice recognition functionality"""
    print("\\n🎤 Testing Listener module...")
    
    try:
        from listener import Listener
        listener = Listener()
        
        print(f"  Calibration status: {listener.is_calibrated_properly()}")
        print(f"  Settings: {listener.get_current_settings()}")
        
        # Test audio devices
        devices = listener.get_audio_devices()
        print(f"  Available audio devices: {len(devices)}")
        
        print("✅ Listener module test completed")
        return True
        
    except Exception as e:
        print(f"❌ Listener module test failed: {e}")
        return False

def test_command_processor():
    """Test command processing functionality"""
    print("\\n🧠 Testing Command Processor...")
    
    try:
        from command_processor import CommandProcessor
        processor = CommandProcessor()
        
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
            result = processor.process_command(command)
            print(f"  Command: '{command}' -> Intent: {result['intent']} (confidence: {result['confidence']:.2f})")
        
        print("✅ Command processor test completed")
        return True
        
    except Exception as e:
        print(f"❌ Command processor test failed: {e}")
        return False

def test_memory():
    """Test memory system functionality"""
    print("\\n🧠 Testing Memory System...")
    
    try:
        from memory import MemoryManager
        memory = MemoryManager()
        
        # Test storing interactions
        interaction_id = memory.store_interaction(
            "Hello C.O.R.T.E.X.!",
            "Hello! I'm C.O.R.T.E.X., your AI assistant.",
            {"test": True}
        )
        print(f"  Stored interaction: {interaction_id}")
        
        # Test retrieving context
        context = memory.retrieve_context("hello", top_k=2)
        print(f"  Retrieved context items: {len(context)}")
        
        # Test storing preferences
        memory.store_user_preference("test_preference", {"setting": "value"})
        print("  Stored user preference")
        
        # Test memory stats
        stats = memory.get_memory_stats()
        print(f"  Memory stats: {stats}")
        
        print("✅ Memory system test completed")
        return True
        
    except Exception as e:
        print(f"❌ Memory system test failed: {e}")
        return False

def test_system_control():
    """Test system control functionality"""
    print("\\n⚙️ Testing System Control...")
    
    try:
        from system_control import SystemController
        controller = SystemController()
        
        # Test system status
        status = controller.get_system_status()
        print(f"  CPU Usage: {status.get('cpu', {}).get('usage_percent', 0):.1f}%")
        print(f"  Memory Usage: {status.get('memory', {}).get('percent', 0):.1f}%")
        print(f"  Disk Usage: {status.get('disk', {}).get('percent', 0):.1f}%")
        
        # Test alerts
        alerts = controller.get_system_alerts()
        print(f"  System alerts: {len(alerts)}")
        
        # Test performance summary
        perf = controller.get_performance_summary()
        print(f"  Performance score: {perf.get('performance_score', 0):.1f}/100")
        print(f"  Status: {perf.get('status', 'Unknown')}")
        
        print("✅ System control test completed")
        return True
        
    except Exception as e:
        print(f"❌ System control test failed: {e}")
        return False

def test_plugins():
    """Test plugin system"""
    print("\\n🔌 Testing Plugin System...")
    
    try:
        from command_processor import CommandProcessor
        processor = CommandProcessor()
        
        # Test plugin loading
        intents = processor.get_available_intents()
        print(f"  Available intents: {len(intents)}")
        
        # Test plugin commands
        plugin_commands = [
            "Tell me a joke",
            "Give me an inspirational quote",
            "What's the weather like?",
            "Create a task to test this"
        ]
        
        for command in plugin_commands:
            result = processor.process_command(command)
            print(f"  Plugin command: '{command}' -> Intent: {result['intent']}")
        
        print("✅ Plugin system test completed")
        return True
        
    except Exception as e:
        print(f"❌ Plugin system test failed: {e}")
        return False

def test_language_model():
    """Test language model functionality"""
    print("\\n🤖 Testing Language Model...")
    
    try:
        from language_model import LanguageModel
        lm = LanguageModel()
        
        print(f"  Language model available: {lm.is_available()}")
        print(f"  Model info: {lm.get_model_info()}")
        
        if lm.is_available():
            # Test basic conversation
            response = lm.get_response("Hello, how are you?")
            print(f"  AI Response: {response[:100]}...")
            
            # Test intent analysis
            intent = lm.analyze_intent("check my CPU usage")
            print(f"  Intent analysis: {intent}")
        else:
            print("  Language model not available (no API key)")
        
        print("✅ Language model test completed")
        return True
        
    except Exception as e:
        print(f"❌ Language model test failed: {e}")
        return False

def main():
    """Run comprehensive test suite"""
    print("🚀 C.O.R.T.E.X. Comprehensive Test Suite")
    print("=" * 50)
    
    # Configure logging
    logging.basicConfig(level=logging.WARNING)  # Reduce noise during testing
    
    tests = [
        ("Module Imports", test_imports),
        ("Speaker Module", test_speaker),
        ("Listener Module", test_listener),
        ("Command Processor", test_command_processor),
        ("Memory System", test_memory),
        ("System Control", test_system_control),
        ("Plugin System", test_plugins),
        ("Language Model", test_language_model)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\\n" + "=" * 50)
    print("📊 TEST SUMMARY")
    print("=" * 50)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
        if result:
            passed += 1
    
    print(f"\\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! C.O.R.T.E.X. is ready to go!")
    else:
        print("⚠️  Some tests failed. Check the output above for details.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
