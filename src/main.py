import serial
import pygame
import sys
import os
import time
from pathlib import Path

class PianoGlovePlayer:
    def __init__(self, port='COM3', baudrate=9600):
        # Initialize pygame mixer
        pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=512)
        pygame.mixer.init()
        
        # Sound mapping
        self.sounds = {}
        self.load_sounds()
        
        # Serial connection
        try:
            self.ser = serial.Serial(port, baudrate, timeout=1)
            print(f"Connected to Arduino on {port}")
        except serial.SerialException as e:
            print(f"Error connecting to Arduino: {e}")
            print("Please check the COM port and try again.")
            sys.exit(1)
        
        # Statistics
        self.notes_played = 0
        self.current_scale = 1
    
    def load_sounds(self):
        """Load all sound files into memory"""
        sounds_dir = Path("../assets/sounds")
        
        if not sounds_dir.exists():
            print("Error: sounds directory not found!")
            print("Please run setup_sounds.py first or manually add sound files.")
            sys.exit(1)
        
        # Load sounds for each scale
        scale_mappings = {
            1: ['C4', 'D4', 'E4', 'F4', 'G4'],
            2: ['C5', 'D5', 'E5', 'F5', 'G5'], 
            3: ['A3', 'B3', 'C4', 'D4', 'E4'],
            4: ['F3', 'G3', 'A3', 'B3', 'C4']
        }
        
        for scale in range(1, 5):
            scale_dir = sounds_dir / f"scale{scale}"
            if scale_dir.exists():
                for note_num in range(1, 6):
                    note_name = scale_mappings[scale][note_num - 1]
                    sound_file = scale_dir / f"{note_name}.mp3"
                    
                    if sound_file.exists():
                        self.sounds[(scale, note_num)] = str(sound_file)
                        print(f"Loaded: Scale {scale}, Note {note_num} -> {note_name}")
                    else:
                        print(f"Warning: Missing sound file {sound_file}")
        
        print(f"Loaded {len(self.sounds)} sound files")
    
    def play_note(self, scale, note):
        """Play a note for the given scale and finger"""
        sound_key = (scale, note)
        
        if sound_key in self.sounds:
            try:
                sound_file = self.sounds[sound_key]
                pygame.mixer.music.load(sound_file)
                pygame.mixer.music.play()
                
                self.notes_played += 1
                print(f"♪ Playing Scale {scale}, Note {note} ({Path(sound_file).stem}) - Total: {self.notes_played}")
                
            except pygame.error as e:
                print(f"Error playing sound: {e}")
        else:
            print(f"No sound mapped for Scale {scale}, Note {note}")
    
    def run(self):
        """Main loop to listen for Arduino messages"""
        print("\n🎹 Piano Glove Player Started!")
        print("Listening for notes from Arduino...")
        print("Press Ctrl+C to quit\n")
        
        try:
            while True:
                if self.ser.in_waiting > 0:
                    line = self.ser.readline().decode().strip()
                    
                    if line.startswith("NOTE:"):
                        try:
                            _, scale_str, note_str = line.split(":")
                            scale = int(scale_str)
                            note = int(note_str)
                            
                            self.play_note(scale, note)
                            
                        except ValueError as e:
                            print(f"Error parsing note data: {line} - {e}")
                    
                    elif line.startswith("SCALE_CHANGE:"):
                        try:
                            new_scale = int(line.split(":")[1])
                            self.current_scale = new_scale
                            print(f"🎵 Scale changed to: {new_scale}")
                        except ValueError as e:
                            print(f"Error parsing scale change: {line} - {e}")
                    
                    elif line:
                        print(f"Arduino: {line}")
                
                time.sleep(0.01)  # Small delay to prevent excessive CPU usage
                
        except KeyboardInterrupt:
            print(f"\n🎹 Piano Glove stopped. Total notes played: {self.notes_played}")
        finally:
            self.ser.close()
            pygame.mixer.quit()

if __name__ == "__main__":
    # Allow user to specify COM port
    port = input("Enter COM port (default: COM3): ").strip() or "COM3"
    
    player = PianoGlovePlayer(port=port)
    player.run()