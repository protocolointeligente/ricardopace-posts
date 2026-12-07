"""Gera refs.npy (assinatura do rosto do Ricardo) para o rostos.py, a partir de clipes onde ele aparece de frente.
Uso: python3 rosto_ref.py refs.npy clipe1.mp4:t1,t2 clipe2.mp4:t1 ...   (clipes já em SDR 1080×1920)"""
import os, sys, numpy as np, cv2
MOD = os.environ.get("FACE_MODELS", "/home/claude/modelos")
det = cv2.FaceDetectorYN.create(os.path.join(MOD, "yunet.onnx"), "", (1080, 1920), 0.7, 0.3, 5000)
rec = cv2.FaceRecognizerSF.create(os.path.join(MOD, "sface.onnx"), "")
refs = []
for arg in sys.argv[2:]:
    src, ts = arg.rsplit(":", 1); cap = cv2.VideoCapture(src)
    for t in map(float, ts.split(",")):
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read()
        if not ok: continue
        f = cv2.resize(f, (1080, 1920)); _, fs = det.detect(f)
        if fs is None: print(src, t, "sem rosto"); continue
        fc = max(fs, key=lambda r: r[2] * r[3]); refs.append(rec.feature(rec.alignCrop(f, fc))[0])
np.save(sys.argv[1], np.array(refs)); print(len(refs), "referências ->", sys.argv[1])
