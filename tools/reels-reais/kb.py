import sys, subprocess
from PIL import Image, ImageOps
src, out, dur, z0, z1, cx, cy = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7])
im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
W, H = im.size
n = int(dur * 30)
p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-",
                      "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-colorspace", "bt709",
                      "-color_primaries", "bt709", "-color_trc", "bt709", out], stdin=subprocess.PIPE)
for i in range(n):
    z = z0 + (z1 - z0) * (i / max(1, n - 1)) ** 0.8
    cw, ch = W / z, W / z * 1920 / 1080
    if ch > H: ch = H; cw = H * 1080 / 1920 / 1
    x = min(max(cx * W - cw / 2, 0), W - cw); y = min(max(cy * H - ch / 2, 0), H - ch)
    p.stdin.write(im.crop((int(x), int(y), int(x + cw), int(y + ch))).resize((1080, 1920), Image.LANCZOS).tobytes())
p.stdin.close(); p.wait(); print(out, im.size)
