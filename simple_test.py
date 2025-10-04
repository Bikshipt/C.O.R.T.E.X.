#!/usr/bin/env python3
"""
Simple C.O.R.T.E.X. Test
"""

import sys
import os

# Add modules directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'modules'))

def test_modules():
    """Test core modules"""
    print("🧪 Testing C.O.R.T.E.X. Modules")
    print("=" * 40)
    
    # Test Speaker
    try:
        from speaker import Speaker
        speaker = Speaker()
        print("✅ Speaker module: OK")
        speaker.shutdown()
    except Exception as e:
        print(f"❌ Speaker module: {e}")
    
    # Test Listener
    try:
        from listener import Listener
        listener = Listener()
        print("✅ Listener module: OK")
    except Exception as e:
        print(f"❌ Listener module: {e}")
    
    # Test Command Processor
    try:
        from command_processor import CommandProcessor
        processor = CommandProcessor()
        print(f"✅ Command processor: OK ({len(processor.intents)} intents)")
    except Exception as e:
        print(f"❌ Command processor: {e}")
    
    # Test System Control
    try:
        from system_control import SystemController
        controller = SystemController()
        status = controller.get_system_status()
        cpu = status.get('cpu', {}).get('usage_percent', 0)
        print(f"✅ System control: OK (CPU: {cpu:.1f}%)")
    except Exception as e:
        print(f"❌ System control: {e}")
    
    # Test Memory
    try:
        from memory import MemoryManager
        memory = MemoryManager()
        print("✅ Memory system: OK")
    except Exception as e:
        print(f"❌ Memory system: {e}")
    
    # Test Language Model
    try:
        from language_model import LanguageModel
        lm = LanguageModel()
        available = lm.is_available()
        print(f"✅ Language model: OK (Available: {available})")
    except Exception as e:
        print(f"❌ Language model: {e}")
    
    print("\n🎉 Basic module tests completed!")

if __name__ == "__main__":
    test_modules()
