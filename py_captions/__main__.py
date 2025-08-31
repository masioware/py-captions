from sys import argv

from transcribe import transcribe_with_whisper
from subtitles import generate_srt

if __name__ == "__main__":
    name = argv[1]

    result = transcribe_with_whisper(name)
    generate_srt(result, name)
