# parallel_process.py
import os
import cv2
import time
from multiprocessing import Pool, cpu_count

ROOT = os.getcwd()
INPUT_DIR = ROOT
OUTPUT_DIR = os.path.join(ROOT, "output_parallel")
os.makedirs(OUTPUT_DIR, exist_ok=True)

VALID_EXT = (".jpg", ".jpeg", ".png")

def process_image(args):
    in_path, out_path = args
    img = cv2.imread(in_path)
    if img is None:
        return False
    img = cv2.resize(img, (128, 128))
    cv2.putText(img, "PDC", (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                1, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.imwrite(out_path, img)
    return True

def build_task_list():
    tasks = []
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
                tasks.append((in_path, out_path))
    return tasks

def run_workers(workers, tasks):
    start = time.perf_counter()
    if len(tasks) == 0:
        end = time.perf_counter()
        return end - start, 0
    # Pool will spawn worker processes
    with Pool(processes=workers) as p:
        results = p.map(process_image, tasks)
    processed = sum(1 for r in results if r)
    end = time.perf_counter()
    return end - start, processed

if __name__ == "__main__":
    # Build tasks once and reuse; outputs will be overwritten on each run
    tasks = build_task_list()
    total_tasks = len(tasks)
    print(f"Total images to process: {total_tasks}")
    # run for 1 to use as baseline (worker=1)
    seq_time, seq_processed = run_workers(1, tasks)
    # some machines have fewer cores; still test 2,4,8 as requested
    workers_list = [2, 4, 8]
    results = []
    for w in workers_list:
        t, pcount = run_workers(w, tasks)
        results.append((w, t))
    # print table
    print("\nWorkers | Time (s) | Speedup")
    print("--------|----------|---------")
    print(f"1       | {seq_time:.2f}   | 1.00x")
    for w, t in results:
        speedup = seq_time / t if t > 0 else float('inf')
        print(f"{w:<7} | {t:.2f}   | {speedup:.2f}x")
