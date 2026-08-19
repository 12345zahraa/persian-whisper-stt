import os
import time
from typing import Final
import speech_recognition as sr
import whisper

# ----------------------------------------------------------------------
# CONFIGURATIONS
# ----------------------------------------------------------------------
MICROPHONE_DURATION: Final[int] = 5 
MICROPHONE_CHUNK_SIZE: Final[int] = 1024
MICROPHONE_FRAME_RATE: Final[int] = 16_000
TEMP_WAV_PATH: Final[str] = "live_recorded_voice.wav"

if __name__ == "__main__":
    os.system('cls' if os.name == 'nt' else 'clear')
    
    recognizer = sr.Recognizer()
    # 🎯 افزایش این مقدار باعث می‌شود میکروفون نسبت به نویز حساس نباشد و فقط صدای بلند شما را بشنود
    recognizer.energy_threshold = 800 
    
    device_list = sr.Microphone.list_microphone_names()
    mic_indices = [idx for idx, name in enumerate(device_list) if "microphone" in name.lower() or "mic" in name.lower()]
    
    audio_data = None
    print("🔍 آماده‌سازی میکروفون...")
    
    for test_index in mic_indices:
        try:
            with sr.Microphone(device_index=test_index, chunk_size=MICROPHONE_CHUNK_SIZE, sample_rate=MICROPHONE_FRAME_RATE) as source:
                print(f"✅ میکروفون فعال شد. همین الان صحبت کن...")
                # ضبط صدا
                audio_data = recognizer.record(source, duration=MICROPHONE_DURATION)
                break
        except Exception:
            continue

    if audio_data is not None:
        with open(TEMP_WAV_PATH, "wb") as f:
            f.write(audio_data.get_wav_data())
            
        print("🤖 در حال تبدیل به متن...")
        model = whisper.load_model("turbo")
        result = model.transcribe(TEMP_WAV_PATH, language="fa", temperature=0.0)
        
        print("\n" + "="*50)
        print(f"📝 متن استخراج شده:\n{result['text']}")
        print("="*50)
        
        # 🗑️ اینجا فایل صوتی بلافاصله پاک می‌شود
        if os.path.exists(TEMP_WAV_PATH):
            os.remove(TEMP_WAV_PATH)
            print("📁 فایل صوتی حذف شد.")
    else:
        print("❌ صدایی ضبط نشد!")