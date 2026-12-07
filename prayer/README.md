# Daily prayer videos (afternoon + night)
Brand: Metricool "Daily prayer" (blogId 7942366). The morning prayer comes from the separate daily-prayer repo/task (07:00).
This folder makes the 12:00 afternoon prayer and the 21:00 night prayer: 9:16, 1080x1920, at least 60 s, AI voice + on-screen text.

## Backgrounds (prayer/bg)
- mountains.mp4, meadow.mp4: the owner's two landscape clips (originals in prayer/src), cropped to remove their baked-in template text and
  placeholder web address, scaled to 1080x1920 and ping-pong looped (12 s / 10 s). No audio (template music not used).
- nightsky.mp4: original 10 s starry-night loop made by make_night_bg.py. Always used for the night prayer.
- Rotation: date.toordinal() odd -> morning = mountains, afternoon = meadow; even -> morning = meadow, afternoon = mountains.

## Voice
ElevenLabs creative_generate_speech, model eleven_multilingual_v2, voice "Omar - Warm Pastor, Calm Narrator" (KevF1uu5w9Pp4ccC5W9K),
generations_count 1, ONE CALL PER PARAGRAPH (exact on-screen timing). Free plan: max ~5 calls per minute, then wait ~65 s.
Download each media url (elevenlabsusercontent.com works with curl).

## Render
python3 prayer/make_prayer.py spec.json  (spec format at the top of make_prayer.py; use "voices": [one mp3 per paragraph]).
~4-6 min per video; run the two in parallel. Output: videos/prayer/<date>-<slot>-prayer.mp4 and -cover.jpg.

## Writing the prayers
- 9 paragraphs, ~150-175 words, so the video runs 64-72 s. Paragraph 1 is the opener; the last is "In Jesus' name I pray. Amen."
- Afternoon opener: "Let us pray." then "Father God, bless the works of my hands. Be with my family ..." (owner's wording), mid-day themes:
  work, strength, wisdom, provision, favour, patience, family, safe return home.
- Night: "Let us pray, before we sleep." Themes: thanks for the day's work, laying down burdens, forgiveness, family safety, rest, peace, new mercies.
- Vary the middle every day (log below). Any quoted verse is KJV, exact, with reference. No promises of healing/wealth, no comment-bait.
