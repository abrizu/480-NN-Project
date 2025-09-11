import sounddevice as recaud
from scipy.io.wavfile import write
import os

""" audio recording function """

def record(filename, duration, fs=16000):

    i = 1
    while True:
        filepath = f"../../frontend/recordings/{filename}-{i}.wav"
        i += 1  # Increment if file exists
        if not os.path.exists(filepath):
            break


    print(f"Recording for {duration} seconds: ")
    audio = recaud.rec(int(duration * fs), samplerate=fs, channels=1)
    recaud.wait()

    write(filepath, fs, audio)
    print(f"Recording saved as {filename}")

record("mod", 8)