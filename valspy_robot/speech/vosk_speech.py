# Simple VOSK speech listener (requires a VOSK model on the Pi)
import os, json
try:
    from vosk import Model, KaldiRecognizer
    import pyaudio
except Exception as e:
    print('VOSK or pyaudio not available:', e)

def listen_once(model_path, timeout=5):
    """Listen once and return recognized text (blocking)."""
    if not os.path.exists(model_path):
        print('VOSK model not found at', model_path)
        return ''
    model = Model(model_path)
    rec = KaldiRecognizer(model, 16000)
    p = pyaudio.PyAudio()
    stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=8000)
    stream.start_stream()
    import time
    start = time.time()
    result_text = ''
    while time.time() - start < timeout:
        data = stream.read(4000, exception_on_overflow=False)
        if rec.AcceptWaveform(data):
            res = json.loads(rec.Result())
            result_text = res.get('text','')
            break
    stream.stop_stream()
    stream.close()
    p.terminate()
    return result_text
