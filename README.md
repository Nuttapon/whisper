# Video Transcription Tool

A simple command-line tool to transcribe MP4 videos (and other audio/video formats) to English text using OpenAI Whisper.

## Setup

1. Install dependencies:
   ```bash
   pipenv install
   ```

2. Activate the virtual environment:
   ```bash
   pipenv shell
   ```

## Usage

### Basic transcription
```bash
python transcribe.py video.mp4
```
This will create a `video.txt` file with the transcription and also display it in the terminal.

### Specify output file
```bash
python transcribe.py video.mp4 -o my_transcript.txt
```

### Choose model size
```bash
python transcribe.py video.mp4 -m large
```

### Full example with all options
```bash
python transcribe.py my_video.mp4 -o transcript.txt -m medium -l en
```

## Command-line Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--output` | `-o` | Output text file path | `input_file.txt` |
| `--model` | `-m` | Whisper model size | `base` |
| `--language` | `-l` | Language code | `en` |

### Available Models

- `tiny` - Fastest, least accurate (~39 MB)
- `base` - Good balance of speed and accuracy (~74 MB)
- `small` - Better accuracy (~244 MB)
- `medium` - Even better accuracy (~769 MB)
- `large` - Best accuracy (~1550 MB)

## Supported File Formats

The tool works with various audio and video formats:
- Video: `.mp4`, `.avi`, `.mov`, `.mkv`
- Audio: `.wav`, `.mp3`, `.m4a`

## Examples

```bash
# Transcribe a meeting recording
python transcribe.py meeting.mp4

# Transcribe with high accuracy
python transcribe.py lecture.mp4 -m large -o lecture_notes.txt

# Quick transcription with tiny model
python transcribe.py audio.mp3 -m tiny
```

## Requirements

- Python 3.11+
- OpenAI Whisper (installed via Pipfile)
- FFmpeg (automatically handled by Whisper)

## Notes

- First run will download the specified Whisper model
- Larger models provide better accuracy but take more time and memory
- The tool automatically detects if the input file exists
- Transcriptions are saved in UTF-8 encoding