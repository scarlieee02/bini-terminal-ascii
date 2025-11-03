#!/usr/bin/env python3
"""
Terminal Media Player - Standalone version
Usage: python bini.py [command] [file]
"""

import sys
import os
import cv2
import time
import numpy as np
import msvcrt
import shutil
from PIL import Image

class FullScreenColorVideoPlayer:
    def __init__(self, color_mode=True):
        self.color_mode = color_mode
        self.chars = "@%#*+=-:. "
        self.playing = False
        self.precompute_char_mapping()
        self.get_terminal_size()
        
    def get_terminal_size(self):
        try:
            size = shutil.get_terminal_size()
            self.terminal_width = size.columns
            self.terminal_height = size.lines - 4
        except:
            self.terminal_width = 120
            self.terminal_height = 40
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def precompute_char_mapping(self):
        self.char_map = {}
        for pixel_value in range(256):
            scale = len(self.chars) - 1
            char_index = min(int(pixel_value / 255 * scale), scale)
            self.char_map[pixel_value] = self.chars[char_index]
    
    def rgb_to_ansi(self, r, g, b):
        if not self.color_mode:
            return ""
        return f"\033[38;2;{r};{g};{b}m"
    
    def reset_color(self):
        return "\033[0m" if self.color_mode else ""
    
    def frame_to_fullscreen_color_ascii(self, frame):
        try:
            original_height, original_width = frame.shape[:2]
            aspect_ratio = original_height / original_width
            
            target_width = self.terminal_width
            target_height = int(target_width * aspect_ratio * 0.5)
            
            if target_height > self.terminal_height:
                target_height = self.terminal_height
                target_width = int(target_height / aspect_ratio / 0.5)
            
            frame_resized = cv2.resize(frame, (target_width, target_height))
            frame_rgb = cv2.cvtColor(frame_resized, cv2.COLOR_BGR2RGB)
            frame_gray = cv2.cvtColor(frame_resized, cv2.COLOR_BGR2GRAY)
            
            ascii_lines = []
            for y in range(target_height):
                line = ""
                last_color = None
                
                for x in range(target_width):
                    brightness = frame_gray[y, x]
                    char = self.char_map[brightness]
                    r, g, b = frame_rgb[y, x]
                    
                    current_color = (r, g, b)
                    if current_color != last_color:
                        color_code = self.rgb_to_ansi(r, g, b)
                        line += color_code
                        last_color = current_color
                    
                    line += char
                
                line += self.reset_color()
                ascii_lines.append(line)
            
            return '\n'.join(ascii_lines), target_width, target_height
            
        except Exception as e:
            return f"Error: {e}", 0, 0
    
    def center_output(self, ascii_art, content_width, content_height):
        lines = ascii_art.split('\n')
        vertical_padding = max(0, (self.terminal_height - content_height) // 2)
        horizontal_padding = max(0, (self.terminal_width - content_width) // 2)
        
        centered_lines = []
        for _ in range(vertical_padding):
            centered_lines.append(" " * self.terminal_width)
        
        for line in lines:
            padded_line = " " * horizontal_padding + line
            centered_lines.append(padded_line)
        
        remaining_lines = self.terminal_height - len(centered_lines)
        for _ in range(remaining_lines):
            centered_lines.append(" " * self.terminal_width)
        
        return '\n'.join(centered_lines)
    
    def play_video(self, video_path):
        self.get_terminal_size()
        
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            print(f"Error: Could not open video {video_path}")
            return False
        
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        original_fps = cap.get(cv2.CAP_PROP_FPS)
        frame_delay = 1.0 / original_fps if original_fps > 0 else 1.0 / 24
        
        self.playing = True
        current_frame = 0
        show_info = True
        start_time = time.time()
        
        try:
            while self.playing and current_frame < total_frames:
                ret, frame = cap.read()
                if not ret:
                    break
                
                ascii_frame, width, height = self.frame_to_fullscreen_color_ascii(frame)
                centered_frame = self.center_output(ascii_frame, width, height)
                
                self.clear_screen()
                
                if show_info:
                    progress = (current_frame / total_frames) * 100
                    elapsed = time.time() - start_time
                    
                    info_line = (f"Frame: {current_frame}/{total_frames} ({progress:.1f}%) | "
                                f"Time: {elapsed:.1f}s | Size: {width}x{height}")
                    print(info_line)
                    print("═" * self.terminal_width)
                
                print(centered_frame)
                
                if show_info:
                    print("═" * self.terminal_width)
                    print("Controls: [Q]uit [F]toggle info [P]ause")
                
                current_frame += 1
                
                if msvcrt.kbhit():
                    key = msvcrt.getch().decode('utf-8').lower()
                    if key == 'q':
                        break
                    elif key == 'f':
                        show_info = not show_info
                    elif key == 'p':
                        print("\nPAUSED - Press any key to continue...")
                        msvcrt.getch()
                
                target_time = current_frame / original_fps
                actual_time = time.time() - start_time
                sleep_time = max(0.001, target_time - actual_time)
                time.sleep(sleep_time)
                
        except Exception as e:
            print(f"Error: {e}")
            return False
        finally:
            cap.release()
            self.playing = False
        
        return True

class ParrotAnimation:
    def __init__(self):
        self.frames = self._create_parrot_frames()
    
    def _create_parrot_frames(self):
        return [
            r"""
   _
  ( \
   \ \
    \ \  
    / /                 
   / / 
  ( (  
   \ \
    ) )
   / / 
  / /  
 ( (   
  \_\  
            """,
            r"""
   _
  ( \
   \ \
    \ \  
    / /                 
   / / 
  ( (  
   \ \
    ) )
   / / 
  / /  
 ( (   
  \_\  
            """
        ]
    
    def animate(self):
        try:
            while True:
                for frame in self.frames:
                    os.system('cls' if os.name == 'nt' else 'clear')
                    print("\033[92m" + frame + "\033[0m")
                    print("🎵 Party Parrot! Press Ctrl+C to stop 🎵")
                    time.sleep(0.3)
        except KeyboardInterrupt:
            print("\n🦜 Parrot has flown away! 🦜")

def main():
    if len(sys.argv) < 2:
        print("Terminal Media Player")
        print("Usage:")
        print("  python bini.py play <video_file>")
        print("  python bini.py parrot")
        print("  python bini.py --help")
        return
    
    command = sys.argv[1]
    
    if command == "play":
        if len(sys.argv) < 3:
            print("Error: Please specify a video file")
            return
        
        video_path = sys.argv[2]
        if not os.path.exists(video_path):
            print(f"Error: File '{video_path}' not found")
            return
        
        player = FullScreenColorVideoPlayer()
        player.play_video(video_path)
    
    elif command == "parrot":
        parrot = ParrotAnimation()
        parrot.animate()
    
    elif command in ["--help", "-h"]:
        print("Terminal Media Player - Play videos as ASCII art")
        print("\nCommands:")
        print("  play <file>    Play a video file")
        print("  parrot         Show animated parrot")
        print("  --help         Show this help")
    
    else:
        print(f"Unknown command: {command}")
        print("Use 'python bini.py --help' for usage information")

if __name__ == "__main__":
    main()