# Daily Money Motivation carousels

Two NEW finance / money-motivation carousels every day, posted by Metricool to the
Daily Money Motivation brand (blogId 7318925, Europe/London) at 12:30 and 19:00.

- content/YYYY-MM-DD.json : the two carousels for that day ({"date", "posts":[...]})
- slides/YYYY-MM-DD_<slot>_<key>/NN.jpg : rendered slides (public raw URLs are what Metricool fetches)
- kit/render.py : renderer (pip: playwright pillow; Chromium). Fonts and the two presenter photos are in kit/.
- kit/schedule_list.py : prints text, time and media URLs for given dates

## Post format (each entry in "posts")
slot (1 = 12:30, 2 = 19:00), key (unique slug), c (cover: 3-4 short lines, max ~11 characters each,
*gold* words), sub (with *highlight*), lab ("Do this…", "Know this…"), pts (exactly 5 of
[title max ~22 chars, "(reason)", bullet, bullet, optional small note]), cta (max ~60 chars),
fin (true adds "Educational content only. Not financial advice."), risk (true adds "Capital at risk."),
cap (hook, one or two lines, a question or "send this to..."), tags (6 hashtags + #DailyMoneyMotivation).
See any file in content/ for an example.

## Rules
- Never repeat a topic or title. Read every key and title in content/*.json and topics-used.txt first.
- UK audience. Any figure, date, rate or rule must be checked on an official or reputable current
  source that day. If it cannot be checked, leave it out. No promised returns, no product picks.
- Mix: mostly practical money, some motivation / discipline; time-sensitive topics on the right date.
- Never post to any other Metricool brand or to TikTok. Instagram carousels stay off until Great says so.
