from whisper import load_model


def transcribe_with_whisper(name, model="base", device="cuda"):
    return load_model(model, device).transcribe(name, beam_size=5)
