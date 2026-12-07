"""Borra só o rosto de terceiros (quem passa ou treina atrás). O rosto do Ricardo é reconhecido (SFace) e fica intacto.
Uso: python3 rostos.py entrada.mp4 saida.mp4 refs.npy"""
import os, sys, subprocess, numpy as np, cv2
MOD = os.environ.get("FACE_MODELS", "/home/claude/modelos")  # modelos fora do repo (ver README)
src, out, refp = sys.argv[1:4]
REF = np.load(refp)
cap = cv2.VideoCapture(src); W = int(cap.get(3)); H = int(cap.get(4)); fps = cap.get(5)
det = cv2.FaceDetectorYN.create(os.path.join(MOD, "yunet.onnx"), "", (W, H), 0.55, 0.3, 5000)
rec = cv2.FaceRecognizerSF.create(os.path.join(MOD, "sface.onnx"), "")
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
    "-i", src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-pix_fmt", "yuv420p",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "copy", "-shortest", out], stdin=subprocess.PIPE)
hold, HOLD, nblur, nme = [], 8, 0, 0
while True:
    ok, f = cap.read()
    if not ok: break
    _, faces = det.detect(f)
    boxes = []
    if faces is not None:
        big = max(fc[2] for fc in faces)
        for fc in faces:
            if fc[2] >= 0.7 * big: nme += 1; continue    # o maior rosto é sempre ele (o assunto, mais perto da câmera)
            x, y, w, h = fc[:4]
            try:
                e = rec.feature(rec.alignCrop(f, fc))
                sim = max(float(rec.match(e, r[None], cv2.FaceRecognizerSF_FR_COSINE)) for r in REF)
            except Exception:
                sim = 0
            if sim > 0.32: nme += 1; continue          # é ele
            boxes.append((x, y, w, h)); nblur += 1
    hold = [(b, k - 1) for b, k in hold if k > 1] + [(b, HOLD) for b in boxes]  # segura alguns quadros: sem piscar
    for (x, y, w, h), _ in hold:
        p = 0.35; x0, y0 = int(max(0, x - w * p)), int(max(0, y - h * p)); x1, y1 = int(min(W, x + w * (1 + p))), int(min(H, y + h * (1 + p)))
        if x1 - x0 < 4 or y1 - y0 < 4: continue
        roi = f[y0:y1, x0:x1]
        b = cv2.GaussianBlur(cv2.resize(roi, (max(2, (x1 - x0) // 8), max(2, (y1 - y0) // 8))), (0, 0), 1.5)
        b = cv2.resize(b, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR)
        m = np.zeros((y1 - y0, x1 - x0), np.float32); cv2.ellipse(m, ((x1 - x0) // 2, (y1 - y0) // 2), ((x1 - x0) // 2, (y1 - y0) // 2), 0, 0, 360, 1, -1)
        m = cv2.GaussianBlur(m, (0, 0), max(1, (x1 - x0) / 12))[..., None]
        f[y0:y1, x0:x1] = (b * m + roi * (1 - m)).astype(np.uint8)
    enc.stdin.write(f.tobytes())
enc.stdin.close(); enc.wait(); print(f"ok {out} terceiros={nblur} ele={nme}")
