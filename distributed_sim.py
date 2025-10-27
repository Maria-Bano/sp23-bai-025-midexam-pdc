# distributed_sim.py
import os
import cv2
import time
import math
from multiprocessing import Process, Manager

ROOT = os.getcwd()
INPUT_DIR = ROOT
OUTPUT_DIR = os.path.join(ROOT, "output_distributed")
os.makedirs(OUTPUT_DIR, exist_ok=True)

VALID_EXT = (".jpg", ".jpeg", ".png")

def process_subset(images, node_id, return_dict):
    start = time.perf_counter()
    processed = 0
    for in_path, out_path in images:
        img = cv2.imread(in_path)
        if img is None:
            continue
        img = cv2.resize(img, (128, 128))
        cv2.putText(img, f"Node{node_id}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                    1, (255, 255, 255), 2, cv2.LINE_AA)
        # ensure parent dir exists
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        cv2.imwrite(out_path, img)
        processed += 1
    end = time.perf_counter()
    return_dict[node_id] = (processed, end - start)

def build_all_images():
    imgs = []
    for cls in os.listdir(INPUT_DIR):
        cls_path = os.path.join(INPUT_DIR, cls)
        if not os.path.isdir(cls_path):
            continue
        if cls == os.path.basename(OUTPUT_DIR):
            continue
        out_cls = os.path.join(OUTPUT_DIR, cls)
        os.makedirs(out_cls, exist_ok=True)
        for fn in os.listdir(cls_path):
            if fn.lower().endswith(VALID_EXT):
                in_path = os.path.join(cls_path, fn)
                out_path = os.path.join(out_cls, fn)
                imgs.append((in_path, out_path))
    return imgs

if __name__ == "__main__":
    all_images = build_all_images()
    total = len(all_images)
    print(f"Total images found: {total}")

    if total == 0:
        print("No images found. Exiting.")
        exit(0)

    # compute sequential baseline (processing but without Node label)
    def seq_process_no_label(images):
        start = time.perf_counter()
        for in_path, out_path in images:
            img = cv2.imread(in_path)
            if img is None:
                continue
            img = cv2.resize(img, (128, 128))
            cv2.putText(img, "PDC", (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                        1, (255, 255, 255), 2, cv2.LINE_AA)
            # save to a temp sequential folder inside output_distributed for baseline
            temp_out = out_path.replace(os.path.join(OUTPUT_DIR), os.path.join(OUTPUT_DIR, "seq_temp"), 1)
            os.makedirs(os.path.dirname(temp_out), exist_ok=True)
            cv2.imwrite(temp_out, img)
        end = time.perf_counter()
        return end - start

    seq_time = seq_process_no_label(all_images)
    print(f"Sequential baseline processing time (for efficiency calc): {seq_time:.2f}s")

    # split images equally between two nodes
    half = math.ceil(total / 2)
    node1 = all_images[:half]
    node2 = all_images[half:]

    manager = Manager()
    return_dict = manager.dict()

    p1 = Process(target=process_subset, args=(node1, 1, return_dict))
    p2 = Process(target=process_subset, args=(node2, 2, return_dict))

    start = time.perf_counter()
    p1.start(); p2.start()
    p1.join(); p2.join()
    end = time.perf_counter()

    n1_processed, n1_time = return_dict.get(1, (0, 0.0))
    n2_processed, n2_time = return_dict.get(2, (0, 0.0))

    print(f"Node 1 processed {n1_processed} images in {n1_time:.2f}s")
    print(f"Node 2 processed {n2_processed} images in {n2_time:.2f}s")
    print(f"Total distributed time: {end - start:.2f}s")
    # Efficiency: (sum of node times) / total_distributed_time relative to sequential baseline
    # We'll compute efficiency over sequential baseline as: (seq_time) / (end - start)
    efficiency = (seq_time / (end - start)) if (end - start) > 0 else 0.0
    print(f"Efficiency: {efficiency:.2f}x over sequential")
