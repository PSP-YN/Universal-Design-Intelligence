# FFmpeg export presets

These are starting points, not universal platform specifications. Confirm current platform limits and delivery requirements before publishing. Keep a high-quality mezzanine master and export derivatives from it.

## Vertical 9:16

```bash
ffmpeg -i input.mov -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart output-vertical.mp4
```

## Square 1:1

```bash
ffmpeg -i input.mov -vf "scale=1080:1080:force_original_aspect_ratio=decrease,pad=1080:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart output-square.mp4
```

## Landscape 16:9

```bash
ffmpeg -i input.mov -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart output-landscape.mp4
```

## Burn in reviewed captions

Only burn captions after the transcript, timing, line breaks and safe-zone placement have been reviewed. Keep a separate caption file where the platform supports selectable captions.

```bash
ffmpeg -i input.mov -vf "subtitles=captions.srt" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart output-captioned.mp4
```

Inspect with `ffprobe` and play the complete export on a second device. Do not assume a successful FFmpeg exit guarantees correct framing, caption readability, loudness or platform acceptance.
