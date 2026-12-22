3D still renderer (no Blender needed). `python3 wood.py` makes wood.bin, then
`gcc -O3 -march=native -ffast-math -fopenmp glasses.c -o g -lm && ./g 1188 2112 260 glasses.bin` (about 5 minutes on 2 cores).
Output: 4 light layers (sun, room, phone, lamp), so a scene script can change the light on every frame. Used by `scene_glasses.py`.
Put the .bin at /home/claude/s27/glasses.bin. It's too big for this repo; rebuild it with the lines above.
