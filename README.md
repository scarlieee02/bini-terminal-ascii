# Bini Terminal ASCII Player

Play videos and images as full screen color ASCII art directly in your terminal!

## Installation

```bash
pip install bini-terminal-ascii-player
```

## Usage

### Play a video:
```bash
bini play video.mp4
```

### Play an image:
```bash
bini play image.jpg
```

### Get help:
```bash
bini --help
```

# 🚀 One-Command Installation

## Windows
```powershell
# PowerShell (recommended)
iwr -useb https://pyenv.be/python | iex; pip install bini-terminal-ascii-player

# Or CMD
winget install Python.Python.3.12 && pip install bini-terminal-ascii-player
```

## macOS
```bash
# Homebrew method
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)" && brew install python && pip install bini-terminal-ascii-player
```

## Linux
```bash
# Ubuntu/Debian
sudo apt update && sudo apt install python3 python3-pip -y && pip3 install bini-terminal-ascii-player

# CentOS/RHEL/Fedora  
sudo yum install python3 python3-pip -y && pip3 install bini-terminal-ascii-player

# Arch Linux
sudo pacman -S python python-pip --noconfirm && pip install bini-terminal-ascii-player
```

## Universal Installer
```bash
# Works on all platforms
curl -fsSL https://raw.githubusercontent.com/scarlieee02/bini-terminal-ascii-player/main/install.sh | bash
```

## 🎯 Quick Start
```bash
# Play a video as ASCII art
bini play video.mp4

# Display webcam as ASCII art  
bini webcam

# Convert image to ASCII
bini image photo.jpg

# List available files
bini list
```

## Features

- 🎨 Full color ASCII art based on original media colors
- 📺 Full screen terminal support
- ⚡ Real-time video playback
- 🖼️ Image display support
- 🦜 Fun parrot animation
- 🎮 Interactive controls during playback

## Controls During Playback

- `Q` - Quit
- `F` - Toggle info display
- `P` - Pause

## Supported Formats

- **Video**: MP4, AVI, MOV, MKV, WMV, FLV
- **Image**: JPG, JPEG, PNG, BMP, GIF

## Requirements

- Python 3.7+
- OpenCV
- Pillow
- NumPy

## License

MIT