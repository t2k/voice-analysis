#!/bin/bash

echo "=========================================="
echo "Audio Download Helper"
echo "=========================================="
echo ""
echo "This script helps download audio from YouTube videos."
echo ""

# Check if yt-dlp is installed
if ! command -v yt-dlp &> /dev/null; then
    echo "yt-dlp not found. Installing..."
    pip3 install yt-dlp
fi

echo ""
echo "Which sample do you want to download?"
echo "1) My Lunch Break narrator"
echo "2) Bobo (Finding Bigfoot)"
echo ""
read -p "Enter choice (1 or 2): " choice

case $choice in
    1)
        output_file="audio_samples/my_lunch_break_sample.wav"
        echo ""
        echo "Enter the YouTube URL for a My Lunch Break video:"
        ;;
    2)
        output_file="audio_samples/bobo_sample.wav"
        echo ""
        echo "Enter the YouTube URL for a Finding Bigfoot clip with Bobo:"
        ;;
    *)
        echo "Invalid choice. Exiting."
        exit 1
        ;;
esac

read -p "URL: " url

echo ""
echo "Downloading audio to $output_file..."
yt-dlp -x --audio-format wav -o "$output_file" "$url"

if [ $? -eq 0 ]; then
    echo ""
    echo "✓ Download complete!"
    echo "Audio saved to: $output_file"
    echo ""
    echo "You may want to edit the file to extract a 10-30 second"
    echo "clip with clear speech using a tool like Audacity."
else
    echo ""
    echo "✗ Download failed. Please check the URL and try again."
fi
