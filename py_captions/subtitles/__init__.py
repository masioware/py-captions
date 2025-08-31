from utils.time import format_time


def generate_srt(transcription, name):
    with open(f"{name}.srt", "w", encoding="utf-8") as f:
        for i, segment in enumerate(transcription["segments"], 1):
            start = format_time(segment["start"])
            end = format_time(segment["end"])

            text = segment["text"].strip()
            f.write(f"{i}\n{start} --> {end}\n{text}\n\n")
