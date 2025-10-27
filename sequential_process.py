# sequential_process.py
import os
import cv2
import time

# Input: current directory (MID_EXAM)
ROOT = os.getcwd()
INPUT_DIR = ROOT
OUTPUT_DIR = os.path.join(ROOT, "output_seq")
os.makedirs(OUTPUT_DIR, exist_ok=True)

VALID_EXT = (".jpg", ".jpeg", ".png")

def process_image(in_path, out_path):
    img = cv2.imread(in_path)
    if img is None:
        return False
    img = cv2.resize(img, (128, 128))
    cv2.putText(img, "PDC", (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                1, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.imwrite(out_path, img)
    return True

def main():
    total = 0
    processed = 0
    start = time.perf_counter()

    for cls in os.listdir(INPUT_DIR):
        cls_path = os.path.join(INPUT_DIR, cls)
        if not os.path.isdir(cls_path):
            continue
        # skip output folder if present
        if cls == os.path.basename(OUTPUT_DIR):
            continue

        out_cls = os.path.join(OUTPUT_DIR, cls)
        os.makedirs(out_cls, exist_ok=True)

        for fn in os.listdir(cls_path):
            if not fn.lower().endswith(VALID_EXT):
                continue
            total += 1
            in_path = os.path.join(cls_path, fn)
            out_path = os.path.join(out_cls, fn)
            ok = process_image(in_path, out_path)
            if ok:
                processed += 1

    end = time.perf_counter()
    print(f"Total images found: {total}")
    print(f"Total images processed: {processed}")
    print(f"Sequential Processing Time: {end - start:.2f} seconds")

if __name__ == "__main__":
    main()
