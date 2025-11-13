# Audio Samples Directory

Place your audio samples here:

- `my_lunch_break_sample.wav` - Voice sample from My Lunch Break YouTube channel narrator
- `bobo_sample.wav` - Voice sample from Bobo (Finding Bigfoot TV series)

## Requirements

- Format: WAV preferred (MP3 also works)
- Duration: 10-30 seconds of clear speech
- Quality: Minimal background noise or music
- Content: Only the target speaker talking

## How to Obtain Samples

### Option 1: Using the download helper script
```bash
../download_audio.sh
```

### Option 2: Manual download from YouTube
```bash
# For My Lunch Break
yt-dlp -x --audio-format wav -o "my_lunch_break_sample.wav" [YOUTUBE_URL]

# For Bobo/Finding Bigfoot
yt-dlp -x --audio-format wav -o "bobo_sample.wav" [YOUTUBE_URL]
```

### Option 3: Extract from existing video files
```bash
ffmpeg -i input_video.mp4 -ss 00:00:10 -t 00:00:20 -ar 16000 -ac 1 output.wav
```
(This extracts 20 seconds starting at 10 seconds into the video)

## Tips for Best Results

1. Choose clips where the speaker is talking clearly
2. Avoid clips with music or other speakers
3. Similar recording quality between samples helps
4. Normalize audio levels if they differ significantly
