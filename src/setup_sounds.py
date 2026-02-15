"""
Setup script to generate placeholder sound files for the Piano Glove project.
This creates empty MP3 files that you can replace with actual audio files.
"""

import os
from pathlib import Path

def create_sound_structure():
    # Define the sound structure
    scales = {
        1: ['C4', 'D4', 'E4', 'F4', 'G4'],
        2: ['C5', 'D5', 'E5', 'F5', 'G5'], 
        3: ['A3', 'B3', 'C4', 'D4', 'E4'],
        4: ['F3', 'G3', 'A3', 'B3', 'C4']
    }
    
    # Create sounds directory
    sounds_dir = Path("../assets/sounds")
    sounds_dir.mkdir(exist_ok=True)
    
    # Create scale subdirectories and placeholder files
    for scale_num, notes in scales.items():
        scale_dir = sounds_dir / f"scale{scale_num}"
        scale_dir.mkdir(exist_ok=True)
        
        for note in notes:
            sound_file = scale_dir / f"{note}.mp3"
            
            # Create empty placeholder file if it doesn't exist
            if not sound_file.exists():
                sound_file.write_bytes(b'')
                print(f"Created placeholder: {sound_file}")
            else:
                print(f"Already exists: {sound_file}")
    
    print(f"\nSound structure created in: {sounds_dir.absolute()}")
    print("\nReplace the placeholder MP3 files with actual audio files before running the piano glove.")
    print("You can use online tone generators or record your own notes.")

if __name__ == "__main__":
    create_sound_structure()