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
import os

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



def conv_audio_to_mel(file_path, output_dir): 
    
    # Convert audio to mel spectrogram and save as .npy file
    # Visualizes the mel spectrogram and saves it as a numpy array.

    y, sr = load_audio(file_path)
    S_dB = mel_spectrogram(y, sr)

    print("Spectrogram shape:", S_dB.shape)

    mel_out = os.path.join(output_dir, "mel_spectrogram.npy")
    np.save(mel_out, S_dB)
    print(f"Mel spectrogram saved at {mel_out}")



def conv_audio_to_pcmwav(input_path, output_dir):

    # Converts audio file to PCM WAV format

    sound = AudioSegment.from_file(input_path)
    
    # Convert to PCM WAV (mono, 16kHz)
    sound = sound.set_channels(1)
    sound = sound.set_frame_rate(16000)

    base_name = os.path.splitext(os.path.basename(input_path))[0]
    output_path = os.path.join(output_dir, f"{base_name}_pcm.wav")
    # print(output_path)

    sound.export(output_path, format="wav", codec="pcm_s16le")

    print(f"Converted and saved as {output_path}")
    return output_path



def recognize_speech(file_path, output_dir):

    # Converts audio to plaintext using Google's speech recognition API

    recognizer = sr.Recognizer()

    try:
        with sr.AudioFile(file_path) as source:
            audio = recognizer.record(source)

        # Recognize speech using Google API
        text = recognizer.recognize_google(audio)

                # Save transcript in sample{i} dir
        transcript_file = os.path.join(output_dir, "transcript.txt")
        with open(transcript_file, "w") as f:
            f.write(text)

        print(f"Transcript saved at {transcript_file}")
        return text

    except sr.UnknownValueError:
        print("Could not understand audio")
        return None
    except sr.RequestError as e:
        print(f"Request error: {e}")
        return None



def path_dir(base_path="../../frontend/output/", prefix="sample"):
    # Ensure base path exists
    os.makedirs(base_path, exist_ok=True)

    # Find existing sample folders
    existing = [d for d in os.listdir(base_path) if d.startswith(prefix)]
    existing_nums = []

    for d in existing:
        try:
            num = int(d.replace(prefix, ""))
            existing_nums.append(num)
        except ValueError:
            continue

    if existing_nums:
        latest_num = max(existing_nums)
        latest_dir = os.path.join(base_path, f"{prefix}{latest_num}")

        # If latest folder is empty → reuse it
        if not os.listdir(latest_dir):  
            return latest_dir

        # Otherwise create a new one
        new_num = latest_num + 1
    else:
        # No sample folders exist yet
        new_num = 1

    # Create new folder
    new_dir = os.path.join(base_path, f"{prefix}{new_num}")
    os.makedirs(new_dir, exist_ok=True)
    return new_dir



def main():

    raw_path = "sample - 2.wav"

    print("=== Audio Processing Module ===")
    print("-------------------------------")
    print("Is raw_path hardcoded? (y/n): ")
    choice = input().strip().lower()

    if choice == 'y':  
        pass  # Example hardcoded path
    else:
        raw_path = input("Enter audio file name (with extension) located in frontend/input/: ")
        raw_path = raw_path + ".wav" if not raw_path.endswith(".wav") else raw_path

    print(f"Using audio file: {raw_path}")
    file_path = f"../../frontend/input/{raw_path}"  # Example file path

    output_dir = path_dir()
    print(f"Saving outputs to: {output_dir}")

    pcm_file_path = conv_audio_to_pcmwav(file_path, output_dir)
    recognize_speech(pcm_file_path, output_dir)
    conv_audio_to_mel(pcm_file_path, output_dir)

if __name__ == "__main__":
    main()