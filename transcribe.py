#!/usr/bin/env python3
import argparse
import sys
import os
import warnings
import whisper
from pathlib import Path
from tqdm import tqdm

# Suppress specific Whisper FP16 warning
warnings.filterwarnings("ignore", message="FP16 is not supported on CPU; using FP32 instead")

def create_progress_callback():
    pbar = None
    
    def progress_hook(chunk):
        nonlocal pbar
        if pbar is None:
            pbar = tqdm(desc="Transcribing", unit="chunk", dynamic_ncols=True)
        pbar.update(1)
    
    def close_progress():
        if pbar:
            pbar.close()
    
    return progress_hook, close_progress

def transcribe_video(input_file, output_file=None, model_size="base", language="en"):
    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' does not exist.")
        return False
    
    try:
        print(f"Loading Whisper model '{model_size}'...")
        model = whisper.load_model(model_size)
        
        print(f"Transcribing '{input_file}'...")
        
        # Create progress bar with estimated duration-based progress
        import time
        
        with tqdm(desc="Transcribing", unit="s", dynamic_ncols=True) as pbar:
            start_time = time.time()
            result = model.transcribe(input_file, language=language, verbose=False)
            elapsed = time.time() - start_time
            pbar.update(int(elapsed))
        
        transcription = result["text"]
        
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(transcription)
            print(f"Transcription saved to: {output_file}")
        else:
            print("\n" + "="*50)
            print("TRANSCRIPTION:")
            print("="*50)
            print(transcription)
            print("="*50)
        
        return True
        
    except Exception as e:
        print(f"Error during transcription: {str(e)}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Transcribe MP4 video to English text using OpenAI Whisper")
    parser.add_argument("input", help="Input MP4 video file path")
    parser.add_argument("-o", "--output", help="Output text file path (optional)")
    parser.add_argument("-m", "--model", choices=["tiny", "base", "small", "medium", "large"], 
                       default="base", help="Whisper model size (default: base)")
    parser.add_argument("-l", "--language", default="en", help="Language code (default: en)")
    
    args = parser.parse_args()
    
    input_path = Path(args.input)
    if not input_path.suffix.lower() in ['.mp4', '.avi', '.mov', '.mkv', '.wav', '.mp3', '.m4a']:
        print("Warning: Input file doesn't have a common video/audio extension.")
    
    output_path = args.output
    if not output_path and args.input:
        output_path = str(input_path.with_suffix('.txt'))
        print(f"No output file specified. Will save to: {output_path}")
    
    success = transcribe_video(args.input, output_path, args.model, args.language)
    
    if success:
        print("Transcription completed successfully!")
    else:
        print("Transcription failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()