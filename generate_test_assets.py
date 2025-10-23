# --------------------------------------------------------------
# Asset Generator for VideoAssemblyTool Testing — v5.0
# Supports: Narration, Placeholder Images, and Optional Background Music
# --------------------------------------------------------------

import os
import random
import wave
import struct
import math
from gtts import gTTS
from PIL import Image, ImageDraw, ImageFont

# ========================
# ⚙️ Configuration
# ========================
GENERATE_BACKGROUND_MUSIC = True  # 🎵 Toggle ON/OFF background music generation
base_audio = "outputs/audio/narration"
base_images = "outputs/images"
music_folder = "assets/music"

os.makedirs(base_audio, exist_ok=True)
os.makedirs(base_images, exist_ok=True)
os.makedirs(music_folder, exist_ok=True)

# ========================
# 🧠 Script Sections
# ========================
script_sections = [
    "Introduction — The Hidden Power:\nElectricity drives modern life, from phones to satellites. Every spark of innovation depends on energy.",
    "What is a Battery? — The Basics:\nA battery is a chemical engine that turns stored energy into electricity, powering our daily lives.",
    "Grid Storage Revolution:\nLarge batteries now store solar and wind power, even when the sun sets or the wind stops.",
    "Beyond Lithium — New Frontiers:\nFlow batteries, hydrogen storage, and next-gen materials expand our clean energy future.",
    "The Future of Energy:\nSmarter, faster, and greener — the next generation of batteries powers a sustainable world.",
    "Conclusion — Powering Tomorrow:\nEnergy storage defines how we power our shared future. The charge begins now."
]

# ========================
# 🔊 Generate Narration
# ========================
print("\n[🔊] Generating narration audio files...\n")
audio_paths = []

for i, text in enumerate(script_sections):
    filename = f"scene_{i+1}.mp3"
    path = os.path.join(base_audio, filename)

    try:
        print(f"  ▶ Scene {i+1}: generating narration...")
        tts = gTTS(text)
        tts.save(path)
        audio_paths.append(path)
        print(f"  ✅ Audio saved: {path}")
    except Exception as e:
        print(f"  ❌ Failed to generate audio for scene {i+1}: {e}")
        audio_paths.append("")

# ========================
# 🖼️ Generate Placeholder Images
# ========================
print("\n[🖼️] Generating placeholder images...\n")
visual_assets = []

for i, text in enumerate(script_sections):
    # Scene title
    title = text.split("—")[0].strip() if "—" in text else f"Scene {i+1}"

    # Random background color for variety
    color = (
        random.randint(40, 120),
        random.randint(60, 160),
        random.randint(100, 200),
    )

    filename = f"scene_{i+1}.jpg"
    path = os.path.join(base_images, filename)

    img = Image.new("RGB", (1920, 1080), color=color)
    draw = ImageDraw.Draw(img)

    font_size = 72
    try:
        font = ImageFont.truetype("arial.ttf", font_size)
    except:
        try:
            font = ImageFont.truetype("DejaVuSans-Bold.ttf", font_size)
        except:
            font = ImageFont.load_default()

    # Word wrapping
    max_width = 1400
    lines = []
    words = title.split(" ")
    line = ""
    for word in words:
        test_line = line + word + " "
        if draw.textlength(test_line, font=font) <= max_width:
            line = test_line
        else:
            lines.append(line.strip())
            line = word + " "
    lines.append(line.strip())

    total_height = len(lines) * (font_size + 10)
    y_start = (1080 - total_height) // 2

    for j, line in enumerate(lines):
        w = draw.textlength(line, font=font)
        x = (1920 - w) / 2
        y = y_start + j * (font_size + 10)
        draw.text((x, y), line, fill="white", font=font, stroke_width=2, stroke_fill="black")

    img.save(path, quality=95)
    visual_assets.append(path)
    print(f"  ✅ Image saved: {path}")

# ========================
# 🎶 Optional Background Music Generator
# ========================
def generate_sine_music(path: str, duration_sec: int = 120, freq: float = 440.0):
    """Generate a soft ambient sine-wave background track for testing."""
    sample_rate = 44100
    amplitude = 16000
    fade_out = int(sample_rate * 3)

    with wave.open(path, 'w') as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        for i in range(int(duration_sec * sample_rate)):
            # Gentle modulation
            freq_mod = freq + 30 * math.sin(i / (sample_rate * 0.5))
            value = int(amplitude * math.sin(2 * math.pi * freq_mod * i / sample_rate))
            # Fade out
            if i > duration_sec * sample_rate - fade_out:
                fade_factor = (duration_sec * sample_rate - i) / fade_out
                value = int(value * fade_factor)
            wav_file.writeframes(struct.pack('<h', value))


background_music = None
if GENERATE_BACKGROUND_MUSIC:
    music_path = os.path.join(music_folder, "background_test.wav")
    print("\n[🎶] Generating background music track...")
    try:
        generate_sine_music(music_path, duration_sec=180, freq=random.choice([220, 330, 440]))
        background_music = music_path
        print(f"  ✅ Background music generated: {music_path}")
    except Exception as e:
        print(f"  ❌ Failed to generate background music: {e}")

# ========================
# 📊 Summary Output
# ========================
print("\n[📁] Asset generation complete!")
print(f"  🔉 Audio files: {len(audio_paths)}")
print(f"  🖼️ Image files: {len(visual_assets)}")
print(f"  🎵 Background music: {'Yes' if background_music else 'No'}")

# ========================
# 📋 Copy-Paste Arrays
# ========================
print("\n[📋] Copy these arrays into your test script:\n")

print("script_sections = [")
for s in script_sections:
    print(f'    "{s}",')
print("]\n")

print("audio_paths = [")
for p in audio_paths:
    print(f'    \"{p}\",')
print("]\n")

print("visual_assets = [")
for v in visual_assets:
    print(f'    \"{v}\",')
print("]\n")

if background_music:
    print(f'background_music = "{background_music}"')
else:
    print("background_music = None")

print("\n✅ Ready to test your VideoAssemblyTool!\n")
