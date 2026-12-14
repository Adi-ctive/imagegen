# imagegen

Local image generation on my own laptop GPU, an RTX 4050 with 6 GB, using SDXL Turbo.
No credits, no queue, and nothing I am working on gets uploaded anywhere. About eight
seconds a picture.

I built it because project after project needed art that did not exist yet, avatars,
covers, banners, sticker sheets, and paying per image for work I would mostly throw
away made no sense.

## How it works

A job is a JSON file. Each entry is a name, a prompt and a seed, so the same entry
always renders the same picture and I can change one line without disturbing the rest
of the set.

```
.venv\Scripts\python paint.py jobs_covers.json
```

The job files kept here are the real ones from the work they were written for:
heritage covers, avatars, banners, sticker sheets and plate art.

## The other pieces

- `paint.py` renders a job file
- `sheet.py` builds a labelled contact sheet so a whole set can be judged at once
- `harm.py` does a guided ground pass around a composited car, leaving the car pixels
  untouched, so a render sits on real ground instead of floating
- `finalize.py` copies the chosen picks into a project as small WebP files

Model weights and output are not committed. `fetch_model.sh` pulls the weights.

Nothing here becomes a final asset without me looking at it against the real thing first.
