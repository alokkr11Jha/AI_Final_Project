from faster_whisper import WhisperModel


class SpeechService:

    def __init__(self):
        self.model = WhisperModel(
            "small",
            device="cpu",
            compute_type="int8"
        )

    def transcribe(self, file_path: str) -> str:

        segments, _ = self.model.transcribe(
            file_path,
            beam_size=5
        )

        text = ""

        for segment in segments:
            text += segment.text + " "

        return text.strip()