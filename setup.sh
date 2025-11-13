#!/bin/bash

echo "=========================================="
echo "Voice Analysis Project Setup"
echo "=========================================="
echo ""

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "pip3 not found. Installing pip..."
    sudo apt-get update
    sudo apt-get install -y python3-pip python3-venv python3-full
fi

# Check if pipx is installed (needed for yt-dlp on Ubuntu 24.04+)
if ! command -v pipx &> /dev/null; then
    echo "pipx not found. Would you like to install it? (recommended for yt-dlp) (y/n)"
    read -r response
    if [[ "$response" =~ ^[Yy]$ ]]; then
        sudo apt-get install -y pipx
        pipx ensurepath
        echo ""
        echo "NOTE: You may need to restart your shell or run 'source ~/.bashrc' after setup."
        echo ""
    fi
fi

# Check if ffmpeg is installed (useful for audio conversion)
if ! command -v ffmpeg &> /dev/null; then
    echo "ffmpeg not found. Would you like to install it? (y/n)"
    read -r response
    if [[ "$response" =~ ^[Yy]$ ]]; then
        sudo apt-get install -y ffmpeg
    fi
fi

# Check if audacity is installed (useful for editing audio clips)
if ! command -v audacity &> /dev/null; then
    echo "audacity not found. Would you like to install it? (y/n)"
    read -r response
    if [[ "$response" =~ ^[Yy]$ ]]; then
        sudo apt-get install -y audacity
        echo ""
        echo "NOTE: On WSL2, Audacity may not play audio, but you can still edit and export clips."
        echo ""
    fi
fi

# Check if yt-dlp is installed (useful for downloading audio from YouTube)
if ! command -v yt-dlp &> /dev/null; then
    echo "yt-dlp not found. Would you like to install it? (y/n)"
    read -r response
    if [[ "$response" =~ ^[Yy]$ ]]; then
        if command -v pipx &> /dev/null; then
            echo "Installing yt-dlp via pipx (recommended)..."
            pipx install yt-dlp
        else
            echo "Installing yt-dlp via apt..."
            sudo apt install -y yt-dlp
            echo ""
            echo "WARNING: apt version may be outdated. Consider installing pipx and running:"
            echo "  pipx install yt-dlp"
            echo ""
        fi
    fi
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo ""
    echo "Creating Python virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo ""
    echo "Virtual environment already exists"
fi

# Activate virtual environment and install dependencies
echo ""
echo "Installing Python dependencies in virtual environment..."
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "=========================================="
echo "Setup complete!"
echo "=========================================="
echo ""
echo "IMPORTANT: Always activate the virtual environment before running scripts:"
echo "  source venv/bin/activate"
echo ""
echo "Next steps:"
echo "1. Activate the virtual environment:"
echo "   source venv/bin/activate"
echo ""
echo "2. Add audio samples to audio_samples/ directory:"
echo "   - my_lunch_break_sample.wav"
echo "   - bobo_sample.wav"
echo ""
echo "3. Use the helper script to download audio:"
echo "   ./download_audio.sh"
echo ""
echo "4. Run the analysis:"
echo "   python3 voice_compare.py"
echo ""
echo "5. To deactivate the virtual environment when done:"
echo "   deactivate"
echo ""
echo "See README.md for detailed instructions."
echo ""
