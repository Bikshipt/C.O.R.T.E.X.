"""
Create a simple activation sound for C.O.R.T.E.X.
This script generates a pleasant activation tone
"""

import pygame
import numpy as np
import os

def create_activation_sound():
    """Create a pleasant activation sound effect"""
    # Initialize pygame mixer
    pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
    
    # Sound parameters
    duration = 1.5  # seconds
    sample_rate = 22050
    samples = int(duration * sample_rate)
    
    # Create a pleasant ascending tone
    t = np.linspace(0, duration, samples)
    
    # Base frequency that ascends
    base_freq = 440  # A4 note
    end_freq = 660   # E5 note
    
    # Create ascending frequency sweep
    freq_sweep = np.linspace(base_freq, end_freq, samples)
    
    # Generate the tone with some harmonics for richness
    tone = np.sin(2 * np.pi * freq_sweep * t)
    tone += 0.3 * np.sin(2 * np.pi * freq_sweep * 2 * t)  # Second harmonic
    tone += 0.1 * np.sin(2 * np.pi * freq_sweep * 3 * t)  # Third harmonic
    
    # Apply envelope (fade in and out)
    envelope = np.ones_like(t)
    fade_samples = int(0.1 * sample_rate)  # 0.1 second fade
    envelope[:fade_samples] = np.linspace(0, 1, fade_samples)
    envelope[-fade_samples:] = np.linspace(1, 0, fade_samples)
    
    tone *= envelope
    
    # Normalize and convert to 16-bit integers
    tone = np.clip(tone, -1, 1)
    tone_int16 = (tone * 32767).astype(np.int16)
    
    # Create stereo sound
    stereo_tone = np.array([tone_int16, tone_int16]).T
    
    # Save as WAV file
    pygame.sndarray.make_sound(stereo_tone)
    
    # Create the sound object
    sound = pygame.sndarray.make_sound(stereo_tone)
    
    # Save to file
    output_path = "assets/activate.wav"
    os.makedirs("assets", exist_ok=True)
    
    # Use pygame to save the sound
    pygame.mixer.Sound(stereo_tone).play()
    
    # For now, we'll create a simple beep using pygame's built-in functionality
    # This is a workaround since pygame doesn't have direct WAV export
    print(f"Activation sound created and played. Save manually to {output_path}")
    
    return sound

if __name__ == "__main__":
    print("Creating C.O.R.T.E.X. activation sound...")
    sound = create_activation_sound()
    print("Activation sound created successfully!")
