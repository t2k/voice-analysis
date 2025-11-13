#!/usr/bin/env python3
"""
Voice Analysis using Resemblyzer
Compares voice samples to determine similarity between speakers.
"""

import numpy as np
from resemblyzer import VoiceEncoder, preprocess_wav
from pathlib import Path
import matplotlib.pyplot as plt


def load_voice_sample(file_path):
    """
    Load and preprocess an audio file.

    Args:
        file_path: Path to the audio file (wav, mp3, etc.)

    Returns:
        Preprocessed waveform array
    """
    print(f"Loading audio from: {file_path}")
    wav = preprocess_wav(file_path)
    return wav


def get_voice_embedding(encoder, wav):
    """
    Generate voice embedding from audio waveform.

    Args:
        encoder: VoiceEncoder instance
        wav: Preprocessed waveform

    Returns:
        Voice embedding vector
    """
    embedding = encoder.embed_utterance(wav)
    return embedding


def calculate_similarity(embedding1, embedding2):
    """
    Calculate cosine similarity between two voice embeddings.

    Args:
        embedding1: First voice embedding
        embedding2: Second voice embedding

    Returns:
        Similarity score between 0 and 1 (higher = more similar)
    """
    similarity = np.dot(embedding1, embedding2) / (
        np.linalg.norm(embedding1) * np.linalg.norm(embedding2)
    )
    return similarity


def visualize_embeddings(embedding1, embedding2, label1, label2):
    """
    Create a simple visualization of the embeddings.

    Args:
        embedding1: First voice embedding
        embedding2: Second voice embedding
        label1: Label for first sample
        label2: Label for second sample
    """
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))

    # Plot embeddings
    ax1.plot(embedding1, label=label1, alpha=0.7)
    ax1.plot(embedding2, label=label2, alpha=0.7)
    ax1.set_title('Voice Embeddings Comparison')
    ax1.set_xlabel('Embedding Dimension')
    ax1.set_ylabel('Value')
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # Plot difference
    diff = np.abs(embedding1 - embedding2)
    ax2.bar(range(len(diff)), diff, alpha=0.7, color='red')
    ax2.set_title('Absolute Difference Between Embeddings')
    ax2.set_xlabel('Embedding Dimension')
    ax2.set_ylabel('Absolute Difference')
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig('voice_comparison.png', dpi=300, bbox_inches='tight')
    print("Visualization saved as 'voice_comparison.png'")
    plt.close()


def main():
    """
    Main function to compare two voice samples.
    """
    # Define paths to audio samples
    sample1_path = Path("audio_samples/my_lunch_break_sample.wav")
    sample2_path = Path("audio_samples/bobo_sample.wav")

    # Check if files exist
    if not sample1_path.exists():
        print(f"ERROR: {sample1_path} not found!")
        print("Please add a voice sample from 'My Lunch Break' narrator")
        return

    if not sample2_path.exists():
        print(f"ERROR: {sample2_path} not found!")
        print("Please add a voice sample from Bobo (Finding Bigfoot)")
        return

    print("Initializing Voice Encoder...")
    encoder = VoiceEncoder()

    print("\n" + "="*60)
    print("VOICE ANALYSIS: My Lunch Break vs Bobo")
    print("="*60 + "\n")

    # Load and process first sample
    print("Processing Sample 1: My Lunch Break narrator")
    wav1 = load_voice_sample(sample1_path)
    embedding1 = get_voice_embedding(encoder, wav1)
    print(f"  ✓ Generated embedding (shape: {embedding1.shape})")

    # Load and process second sample
    print("\nProcessing Sample 2: Bobo (Finding Bigfoot)")
    wav2 = load_voice_sample(sample2_path)
    embedding2 = get_voice_embedding(encoder, wav2)
    print(f"  ✓ Generated embedding (shape: {embedding2.shape})")

    # Calculate similarity
    print("\nCalculating similarity...")
    similarity = calculate_similarity(embedding1, embedding2)

    # Display results
    print("\n" + "="*60)
    print("RESULTS")
    print("="*60)
    print(f"Similarity Score: {similarity:.4f}")
    print(f"Percentage Match: {similarity * 100:.2f}%")
    print()

    # Interpretation
    if similarity > 0.85:
        print("INTERPRETATION: Very high similarity - likely the same speaker")
    elif similarity > 0.75:
        print("INTERPRETATION: High similarity - possibly the same speaker")
    elif similarity > 0.65:
        print("INTERPRETATION: Moderate similarity - some vocal characteristics match")
    else:
        print("INTERPRETATION: Low similarity - likely different speakers")

    print("\nNote: Similarity scores above 0.75 typically indicate the same speaker,")
    print("while scores below 0.65 usually indicate different speakers.")
    print("="*60 + "\n")

    # Create visualization
    print("Generating visualization...")
    visualize_embeddings(
        embedding1, embedding2,
        "My Lunch Break", "Bobo"
    )

    print("\nAnalysis complete!")


if __name__ == "__main__":
    main()
