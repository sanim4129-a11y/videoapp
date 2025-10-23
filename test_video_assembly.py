# --------------------------------------------------------------
# Test Script for VideoAssemblyTool — v4.0 (Docker-Ready)
# --------------------------------------------------------------

import os
import time
import random
from tools.video_assembly_tool import VideoAssemblyTool

# 1️⃣ Initialize
print("\n🎬 Starting VideoAssemblyTool Test (v4.0)\n")
tool = VideoAssemblyTool()

# 2️⃣ Setup folders
os.makedirs("output", exist_ok=True)
os.makedirs("outputs/audio/narration", exist_ok=True)
os.makedirs("outputs/images", exist_ok=True)

# 3️⃣ Example script sections
script_sections = [
    "Introduction — The Hidden Power:\nElectricity is the lifeblood of our modern world. From smartphones to satellites, every spark of innovation depends on reliable energy storage.",
    "What is a Battery? — The Basics:\nA battery is more than a simple container of power. It’s a dynamic chemical engine that converts stored energy into usable electricity, cell by cell.",
    "Beyond Our Pockets — Grid-Scale Storage:\nLarge-scale batteries are transforming how we store renewable energy. They allow us to harness solar and wind power even when the sun sets or the wind stops.",
    "More Than Batteries — Diverse Storage Technologies:\nWhile lithium-ion leads the market, new solutions like flow batteries, compressed air, and hydrogen storage promise to expand our clean energy toolkit.",
    "The Future — Cleaner, Greener, More Efficient:\nThe next generation of storage tech aims to deliver faster charging, higher capacity, and lower environmental impact, empowering a more sustainable world.",
    "Conclusion — Powering Tomorrow:\nEnergy storage is no longer a luxury—it’s a necessity. As we innovate beyond limits, batteries and their successors will define how we power our shared future."
]

# 4️⃣ Audio + visual placeholders (replace with real files when ready)
audio_paths = [
    "outputs/audio/narration/scene_1.mp3",
    "outputs/audio/narration/scene_2.mp3",
    "outputs/audio/narration/scene_3.mp3",
    "outputs/audio/narration/scene_4.mp3",
    "outputs/audio/narration/scene_5.mp3",
    "outputs/audio/narration/scene_6.mp3",
]

visual_assets = [
    "outputs/images/scene_1.jpg",
    "outputs/images/scene_2.jpg",
    "outputs/images/scene_3.jpg",
    "outputs/images/scene_4.jpg",
    "outputs/images/scene_5.jpg",
    "outputs/images/scene_6.jpg",
]

# 5️⃣ Output destination and settings
output_path = "output/final_video.mp4"
enable_subtitles = True
enable_captions = False
resolution = (1920, 1080)
music_folder = "assets/music"

# 6️⃣ Auto-select background music
background_music = None
if os.path.exists(music_folder):
    mp3_files = [f for f in os.listdir(music_folder) if f.lower().endswith(".mp3")]
    if mp3_files:
        background_music = os.path.join(music_folder, random.choice(mp3_files))
        print(f"[🎵] Selected background music: {os.path.basename(background_music)}")
    else:
        print(f"[🎵] No .mp3 files found in '{music_folder}', skipping background music.")
else:
    print(f"[🎵] Music folder '{music_folder}' not found, skipping background music.")

# 7️⃣ Start rendering
try:
    start_time = time.time()
    print("\n⚙️  Starting high-quality video assembly...\n")

    result = tool._run(
        script_sections=script_sections,
        audio_paths=audio_paths,
        visual_assets=visual_assets,
        output_path=output_path,
        subtitles=enable_subtitles,
        captions=enable_captions,
        background_music=background_music,
        resolution=resolution,
    )

    elapsed = time.time() - start_time
    print("\n✅ Video created successfully!")
    print(f"📂 Output file: {result}")
    if enable_subtitles:
        print(f"📝 Subtitle file: {output_path.replace('.mp4', '.srt')}")
    if background_music:
        print(f"🎶 Background music used: {os.path.basename(background_music)}")

    print(f"⏱️  Total render time: {elapsed:.2f} seconds")

except Exception as e:
    print(f"\n❌ Video generation failed: {e}")

print("\n🏁 Test complete.")
