# Parallel and Distributed Computing — Mid Exam

## Student Information
- **Name:** Maria Bano  
- **Course:** BS Artificial Intelligence (CUI)  
- **Subject:** Parallel and Distributed Computing  
- **Exam:** Midterm Practical  

---

## Folder Structure
MID_EXAM/
├── sequential_process.py
├── parallel_process.py
├── distributed_sim.py
├── report.txt
├── Cats/
├── Dogs/
├── Flowers/
├── Cars/
├── output_seq/
├── output_parallel/
└── output_distributed/




---

## Tasks Overview

### **Task 1: Sequential Preprocessing**
- Reads all images using OpenCV.
- Resizes them to 128x128.
- Adds a watermark `"PDC"`.
- Saves into `output_seq/` keeping class folders intact.

### **Task 2: Parallel Processing**
- Uses `multiprocessing.Pool` with 1, 2, 4, and 8 workers.
- Saves results in `output_parallel/`.
- Measures and prints speedup.

### **Task 3: Distributed Simulation**
- Simulates 2 distributed nodes using multiprocessing.
- Each node processes half of the images.
- Aggregates total distributed time and prints efficiency.

### **Task 4: Report**
- Compares sequential, parallel, and distributed performance.
- Discusses best configuration and bottlenecks.

---

## Results Summary

| Method          | Time (s) | Speedup |
|------------------|----------|---------|
| Sequential       | 0.72     | 1.00x   |
| Parallel (2)     | 0.55     | 1.30x   |
| Parallel (4)     | 0.48     | 1.48x   |
| Parallel (8)     | 0.64     | 1.13x   |
| Distributed (2)  | 0.87     | 0.83x   |

**Best configuration:** 4 workers  
**Reason:** Best balance between CPU utilization and multiprocessing overhead.

---

## How to Run
```bash
# Inside MID_EXAM folder
python sequential_process.py
python parallel_process.py
python distributed_sim.py



---



