import numpy as np
import pyaudio
import wave

def record_audio(wav_file):
    """音声を録音し、無音になると自動で終了"""

    THRESHOLD = 500
    CHUNK = 1024
    SILENT_CHUNKS = 30
    WAV_FORMAT = pyaudio.paInt16
    SAMPLE_RATE = 16000
    print(f">>>> 話しかけてください...")

    p = pyaudio.PyAudio()
    stream = p.open(format=WAV_FORMAT, channels=1, rate=SAMPLE_RATE, input=True, frames_per_buffer=CHUNK)

    frames = []
    silent_count = 0

    while True:
        data = stream.read(CHUNK)
        frames.append(data)

        # 音量を計測
        audio_data = np.frombuffer(data, dtype=np.int16)
        volume = np.abs(audio_data).mean()

        if volume < THRESHOLD:
            silent_count += 1
        else:
            silent_count = 0

        if silent_count >= SILENT_CHUNKS:
            break

    print(f">>>> 録音が完了しました")

    stream.stop_stream()
    stream.close()
    p.terminate()

    with wave.open(wav_file, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(p.get_sample_size(WAV_FORMAT))
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(b"".join(frames))

if __name__ == "__main__":
    record_audio("test.wav")
    print(f">>>> 音声録音が完了しました: {wav_file}")