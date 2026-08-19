import whisper
import os
import subprocess

def fix_for_terminal(text):
    """
    این تابع کلمات جملات فارسی را معکوس می‌کند تا ترمینال ویندوز 
    آن‌ها را به ترتیب درست و خوانا (راست به چپ) نمایش دهد.
    """
    if not text:
        return ""
    words = text.split()
    return " ".join(reversed(words))

def convert_to_clean_wav(input_path, output_path):
    if os.path.exists(output_path):
        try:
            os.remove(output_path)
        except:
            pass
    try:
        # چاپ پیام به صورت اصلاح شده در ترمینال
        print(fix_for_terminal("🔄 در حال تبدیل فایل صوتی..."))
        subprocess.run([
            'ffmpeg.exe', '-y', '-i', input_path, 
            '-ar', '16000', '-ac', '1', '-c:a', 'pcm_s16le', output_path
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def speech_to_text_persian(audio_file_path):
    wav_temp_path = "temp_clean_audio.wav"
    
    if convert_to_clean_wav(audio_file_path, wav_temp_path):
        target_audio = wav_temp_path
    else:
        target_audio = audio_file_path

    print(fix_for_terminal("⚡ در حال پردازش با Whisper (small)..."))
    model = whisper.load_model("small")
    
    result = model.transcribe(target_audio, language="fa", temperature=0.0)
    text = result["text"]
    
    # چاپ کاملاً مرتب و راست‌چین شده در ترمینال شما
    print("\n" + "="*50)
    print(f"{fix_for_terminal('📝 [متن فارسی استخراج شده]:')}\n{fix_for_terminal(text)}")
    print("="*50 + "\n")
    
    # ذخیره در فایل به صورت استاندارد
    output_text_file = "result.txt"
    with open(output_text_file, "w", encoding="utf-8") as f:
        f.write(text)
    
    if os.path.exists(wav_temp_path):
        try:
            os.remove(wav_temp_path)
        except:
            pass

if __name__ == "__main__":
    audio_input = "Recording.m4a" 
    
    if os.path.exists(audio_input):
        speech_to_text_persian(audio_input)
    else:
        print(f"❌ Error: File '{audio_input}' not found!")