import re
from record_audio import record_audio
from voicebox_client import text_to_speech
from whiper_client import transcribe_audio

def main_loop():
    text_to_speech("こんにちは、世界！")

    while True:
        try:
            wav_file = "whisper.wav"
            record_audio(wav_file)

            user = transcribe_audio(wav_file)
            if user == "さようなら":
                text_to_speech("さようなら")
                break
            else:
                text_to_speech("要件はなんですか")
        except Exception as e:
            print(f">>>> エラーが発生しました: {e}")

if __name__ == "__main__":
    main_loop()