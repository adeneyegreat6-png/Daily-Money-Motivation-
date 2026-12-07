# Scheduled-task changes (7 Dec 2026) - APPLIED with the owner's OK the same day

## 1. NEW task "Daily afternoon and night prayer videos" - every day 08:43 Europe/London
Makes today's 12:00 afternoon prayer and 21:00 night prayer with this folder's pipeline (see README.md), voices them with
ElevenLabs (one call per paragraph, Omar voice; vidIQ fallback if credits run out), hosts them in videos/prayer/, and schedules
per prayer: Instagram+Facebook+TikTok Reel post and a YouTube Short, each with a first comment. Afternoon background =
mountains on even date ordinals, meadow on odd; night = nightsky.

## 2. CHANGE to existing task "Daily Prayer video -> Metricool" (morning prayer, daily-prayer repo)
- Schedule at 07:00 instead of 06:30 (duplicate check for 07:00).
- Backgrounds: instead of bg 1 / bg 2, download
  https://raw.githubusercontent.com/adeneyegreat6-png/Daily-Money-Motivation-/main/prayer/bg/mountains.mp4 and .../meadow.mp4
  (1080x1920, cropped, looping). Use mountains when the posting date's toordinal() is ODD, meadow when EVEN (the afternoon prayer
  uses the other one). Loop the clip under the text (ffmpeg -stream_loop -1), darkened for readability; for 16:9, scale a blurred,
  darkened copy to fill 1920x1080 and put the sharp 9:16 clip in the centre. Check frames for readable text before scheduling.
