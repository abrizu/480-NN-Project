"""
using librosa lib for handling audio frequencies.
using matplot lib for handing data analysis / graphs.
using pydub for audio format conversion.
"""

import librosa
import librosa.display
import speech_recognition as sr
import matplotlib.pyplot as plt
import numpy as np
from pydub import AudioSegment
import re
from collections import Counter

# Load audio file (mono, 16kHz recommended)

def load_audio(file_path, sr=16000):
    y, sr = librosa.load(file_path, sr=sr)
    return y, sr

def mel_spectrogram(y, sr, n_mels=128, fmax=8000):

    # Generates the mel spectrogram and visualizes it

    S = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=n_mels, fmax=fmax)
    S_dB = librosa.power_to_db(S, ref=np.max)

    # Display spectrogram
    plt.figure(figsize=(10, 4))
    librosa.display.specshow(S_dB, sr=sr, x_axis='time', y_axis='mel')
    plt.colorbar(format='%+2.0f dB')
    plt.title("Mel Spectrogram")
    plt.tight_layout()
    plt.show()
    return S_dB

def conv_audio_to_mel(file_path): 
    
    # Convert audio to mel spectrogram and save as .npy file
    # Visualizes the mel spectrogram and saves it as a numpy array.

    y, sr = load_audio(file_path)
    S_dB = mel_spectrogram(y, sr)

    print("Spectrogram shape:", S_dB.shape)
    np.save("./graphs/mel_spectrogram.npy", S_dB)
    print("Mel spectrogram saved as mel_spectrogram.npy")

def conv_audio_to_pcmwav(input_path):

    # Converts audio file to PCM WAV format

    sound = AudioSegment.from_file(input_path)
    
    # Convert to PCM WAV (mono, 16kHz)
    sound = sound.set_channels(1)
    sound = sound.set_frame_rate(16000)

    output_path = f"{input_path.replace('.wav','_pcm.wav')}"
    sound.export(output_path, format="wav", codec="pcm_s16le")

    print(f"Converted and saved as {output_path}")
    return output_path

def recognize_speech(file_path):

    # Converts audio to plaintext using Google's speech recognition API

    recognizer = sr.Recognizer()

    try:
        with sr.AudioFile(file_path) as source:
            audio = recognizer.record(source)

        # Recognize speech using Google API
        text = recognizer.recognize_google(audio)
        return text

    except sr.UnknownValueError:
        print("Could not understand audio")
        return None
    except sr.RequestError as e:
        print(f"Request error: {e}")
        return None



def main():

    raw_path = "test-1.wav"
    file_path = f"./recordings/{raw_path}"  # Example file path

    pcm_file_path = conv_audio_to_pcmwav(file_path)
    transcript = recognize_speech(pcm_file_path) # Data model 1 - Speech to Text
    print("Transcription:", transcript)
    
    conv_audio_to_mel(file_path) # Data model 2 - Mel Spectrogram
    
if __name__ == "__main__":
    main()