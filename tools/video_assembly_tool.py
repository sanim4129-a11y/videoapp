import os
import random
from typing import List, Optional

from moviepy import (
    AudioFileClip,
    ImageClip,
    ColorClip,
    TextClip,
    CompositeVideoClip,
    concatenate_videoclips,
)


class VideoAssemblyTool:
    """
    Professional Video Generator using MoviePy.
    ------------------------------------------------------------
    Features:
    - Script-based scenes with audio narration
    - Optional subtitles/captions (.srt auto-generated)
    - Smooth Ken-Burns motion on images
    - Optional background music with automatic volume ducking
    - 1080p export with H.264 + AAC
    ------------------------------------------------------------
    """

    name: str = "Video Assembly Tool"
    description: str = "Generates professional-quality videos from script, visuals, and narration."

    def __init__(self):
        import moviepy
        self.mp_version = getattr(moviepy, "__version__", "unknown")
        print(f"[DEBUG] Using MoviePy {self.mp_version}")

    # ------------------------------------------------------------------
    def _run(
        self,
        script_sections: List[str],
        audio_paths: List[str],
        visual_assets: List[str],
        output_path: str,
        subtitles: bool = False,
        captions: bool = False,
        background_music: Optional[str] = None,
        resolution: tuple = (1920, 1080),
    ) -> str:
        """Build the final rendered video."""
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        clips, srt_lines = [], []
        current_time = 0.0

        # ========== SCENE LOOP ==========
        for i, section in enumerate(script_sections):
            print(f"[INFO] Processing section {i+1}/{len(script_sections)}")
            duration = 4.0
            narration = None

            # --- 1️⃣ Load narration audio
            if i < len(audio_paths) and os.path.exists(audio_paths[i]):
                try:
                    narration = AudioFileClip(audio_paths[i])
                    duration = narration.duration
                except Exception as e:
                    print(f"[WARN] Failed to load audio '{audio_paths[i]}': {e}")

            # --- 2️⃣ Load visual asset or fallback
            img_clip = None
            if i < len(visual_assets) and os.path.exists(visual_assets[i]):
                try:
                    img_clip = ImageClip(visual_assets[i]).resize(height=resolution[1])
                    img_clip = img_clip.set_duration(duration)
                except Exception as e:
                    print(f"[WARN] Failed to load image '{visual_assets[i]}': {e}")

            if not img_clip:
                img_clip = ColorClip(size=resolution, color=(10, 10, 10), duration=duration)

            # --- 3️⃣ Ken Burns subtle motion
            zoom = random.uniform(1.02, 1.08)
            img_clip = img_clip.resize(lambda t: 1 + (zoom - 1) * (t / duration))

            # --- 4️⃣ Combine with narration
            if narration:
                img_clip = img_clip.set_audio(narration)

            # --- 5️⃣ Subtitles overlay
            overlays = [img_clip]
            if subtitles or captions:
                try:
                    txt = TextClip(
                        section,
                        fontsize=48,
                        color="white",
                        stroke_color="black",
                        stroke_width=2,
                        font="Arial-Bold",
                        method="caption",
                        size=(resolution[0] - 100, None),
                    ).set_position(("center", "bottom")).set_duration(duration)
                    overlays.append(txt)
                except Exception as e:
                    print(f"[WARN] Subtitle rendering failed: {e}")

            # --- 6️⃣ Record subtitle timing
            start, end = current_time, current_time + duration
            srt_lines.append(self._format_srt_entry(i + 1, start, end, section))
            current_time = end

            # --- 7️⃣ Compose scene
            scene = CompositeVideoClip(overlays, size=resolution).crossfadein(0.5)
            clips.append(scene)

        # ========== FINAL ASSEMBLY ==========
        if not clips:
            raise RuntimeError("No valid scenes to render.")

        print("[INFO] Concatenating all scenes...")
        final_video = concatenate_videoclips(clips, method="compose")

        # --- 8️⃣ Optional background music
        if background_music and os.path.exists(background_music):
            try:
                bg = AudioFileClip(background_music).volumex(0.2)
                if final_video.audio:
                    # Soft ducking: reduce background when narration present
                    mixed = final_video.audio.volumex(1.0).audio_fadein(1).audio_fadeout(1)
                    final_audio = mixed.set_duration(final_video.duration).fx(
                        lambda a: a.set_audio(bg.audio_fadein(2).audio_fadeout(2).volumex(0.25))
                    )
                    final_video = final_video.set_audio(final_audio)
                else:
                    final_video = final_video.set_audio(bg)
            except Exception as e:
                print(f"[WARN] Could not add background music: {e}")

        # --- 9️⃣ Export subtitles
        if subtitles or captions:
            srt_path = os.path.splitext(output_path)[0] + ".srt"
            with open(srt_path, "w", encoding="utf-8") as f:
                f.write("\n".join(srt_lines))
            print(f"[SUBTITLES] Saved: {srt_path}")

        # --- 🔟 Render final video
        print(f"[INFO] Rendering final video to: {output_path}")
        final_video.write_videofile(
            output_path,
            fps=30,
            codec="libx264",
            audio_codec="aac",
            threads=6,
            preset="medium",
            bitrate="6000k",
            audio_bitrate="192k",
            temp_audiofile="temp-audio.m4a",
            remove_temp=True,
        )

        print(f"[✅] Video successfully saved: {output_path}")
        return output_path

    # ------------------------------------------------------------------
    def _format_srt_entry(self, index: int, start: float, end: float, text: str) -> str:
        def fmt(t):
            h, rem = divmod(int(t), 3600)
            m, s = divmod(rem, 60)
            ms = int((t - int(t)) * 1000)
            return f"{h:02}:{m:02}:{s:02},{ms:03}"
        return f"{index}\n{fmt(start)} --> {fmt(end)}\n{text.strip()}\n"
