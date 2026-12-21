# Video, part 2 (6:47)

Covers `../audio/part2.mp3` only. Part 1 has no timestamps or images yet.

- `times.txt`: start time of each picture (123 lines)
- `images/`: the 123 pictures, `000.jpg` to `122.jpg` (AI generated, Higgsfield z_image)
- `urls.txt`: Higgsfield generation IDs, same order
- `render.py`: builds `aztec_cacao_part2.mp4` (needs Python with Pillow, and ffmpeg)

Run it from this folder:

```bash
python3 render.py
```

The MP4 is not stored in Git because of its size.
