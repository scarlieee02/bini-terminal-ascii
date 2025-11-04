#!/bin/bash

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

echo -e "${CYAN}"
echo "╔══════════════════════════════════════╗"
echo "║    BINI Terminal ASCII Player        ║"
echo "║         Installation Script          ║"
echo "╚══════════════════════════════════════╝"
echo -e "${NC}"

# Detect OS
detect_os() {
    case "$(uname -s)" in
        Darwin*)    OS="macOS" ;;
        Linux*)     OS="Linux" ;;
        CYGWIN*|MINGW*|MSYS*) OS="Windows" ;;
        *)          OS="UNKNOWN" ;;
    esac
    echo -e "${YELLOW}Detected OS: $OS${NC}"
}

# Check if Python is installed
check_python() {
    if command -v python3 &>/dev/null; then
        PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
        echo -e "${GREEN}✅ Python $PYTHON_VERSION is installed${NC}"
        return 0
    else
        echo -e "${RED}❌ Python3 is not installed${NC}"
        return 1
    fi
}

# Install Python based on OS
install_python() {
    echo -e "${YELLOW}📥 Installing Python...${NC}"
    
    case "$OS" in
        "macOS")
            # Check for Homebrew
            if ! command -v brew &>/dev/null; then
                echo -e "${YELLOW}Installing Homebrew...${NC}"
                /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
            fi
            brew install python
            ;;
        "Linux")
            if command -v apt &>/dev/null; then
                sudo apt update && sudo apt install python3 python3-pip -y
            elif command -v yum &>/dev/null; then
                sudo yum install python3 python3-pip -y
            elif command -v pacman &>/dev/null; then
                sudo pacman -S python python-pip --noconfirm
            else
                echo -e "${RED}❌ Unsupported Linux package manager${NC}"
                exit 1
            fi
            ;;
        "Windows")
            echo -e "${YELLOW}Please install Python from https://python.org${NC}"
            echo -e "${YELLOW}Make sure to check 'Add Python to PATH' during installation${NC}"
            exit 1
            ;;
        *)
            echo -e "${RED}❌ Unsupported operating system${NC}"
            exit 1
            ;;
    esac
}

# Install BINI package
install_bini() {
    echo -e "${YELLOW}📦 Installing BINI Terminal ASCII Player...${NC}"
    
    # Use pip3 if available, otherwise pip
    if command -v pip3 &>/dev/null; then
        PIP_CMD="pip3"
    else
        PIP_CMD="pip"
    fi
    
    $PIP_CMD install bini-terminal-ascii-player
    
    if [ $? -eq 0 ]; then
        echo -e "${GREEN}✅ BINI installed successfully!${NC}"
    else
        echo -e "${RED}❌ Failed to install BINI${NC}"
        exit 1
    fi
}

# Verify installation
verify_installation() {
    echo -e "${YELLOW}🔍 Verifying installation...${NC}"
    
    if command -v bini &>/dev/null; then
        echo -e "${GREEN}✅ BINI command is available${NC}"
        bini --version
    else
        echo -e "${RED}❌ BINI command not found${NC}"
        echo -e "${YELLOW}Try running: pip install bini-terminal-ascii-player${NC}"
        exit 1
    fi
}

# Main installation process
main() {
    detect_os
    
    if ! check_python; then
        install_python
    fi
    
    install_bini
    verify_installation
    
    echo -e "${GREEN}"
    echo "🎉 Installation complete!"
    echo ""
    echo "📖 Quick start:"
    echo "   bini play video.mp4     # Play video as ASCII"
    echo "   bini webcam             # Webcam ASCII capture"
    echo "   bini image photo.jpg    # Convert image to ASCII"
    echo "   bini --help             # Show all commands"
    echo -e "${NC}"
}

# Run main function
main