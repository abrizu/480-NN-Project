from pytube import YouTube
from pydub import AudioSegment
import os

from pytubefix import YouTube
from pytubefix.cli import on_progress

def download_youtube_audio(url):
    url = "https://www.youtube.com/watch?v=zaDL4-FzKWs"

    yt = YouTube(url, on_progress_callback=on_progress)
    print(yt.title)

    ys = yt.streams.get_audio_only()
    return ys.download()

def m4a_to_wav(input_file, output_file=None):
    """
    Convert .m4a audio file to .wav using pydub.

    Args:
        input_file (str): path to the .m4a file
        output_file (str): path to save .wav file (optional)
                          If None, uses same name as input with .wav extension

    Returns:
        str: path to the saved .wav file
    """
    if output_file is None:
        output_file = os.path.splitext(input_file)[0] + ".wav"

    # Load the m4a file
    audio = AudioSegment.from_file(input_file, format="m4a")

    # Export as wav
    audio.export(output_file, format="wav")

    return os.path.abspath(output_file)


# Example usage:
# m4a_to_mp3("audio.m4a", "audio.mp3")

def main():
    url = "https://www.youtube.com/watch?v=zaDL4-FzKWs"
    m4a_to_wav(download_youtube_audio(url), "audio.wav")

if __name__ == "__main__":
    main()

