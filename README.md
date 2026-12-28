# Python Mini Projects

A collection of small, practical Python projects built to practice modular code structure, file handling, and basic image processing.

---

## Projects Overview

| Project | Folder | Focus |
| --- | --- | --- |
| **Log File Analyzer** | `Project_1_ReadLogs/` | Modules & packages, OOP, decorators, file I/O |
| **Image Grayscale & Quantization** | `Project_2_Black_Photo/` | Grayscale conversion, quantization, visual comparison |

---

## 1. Log File Analyzer (`Project_1_ReadLogs`)

A modular Python script that reads and analyzes log entries from `logs.txt`. The logic is organized as a package under `analyzer/` instead of putting everything into a single file.

### Structure

```text
Project_1_ReadLogs/
├── analyzer/
│   ├── __init__.py
│   ├── decorators.py
│   ├── engine.py
│   └── models.py
├── logs.txt
└── main.py
```

### How to Run

```bash
cd Project_1_ReadLogs
python main.py
```

### Terminal Output Screenshot

---

## 2. Image Grayscale & Quantization (`Project_2_Black_Photo`)

A Python script (`Pro.py`) that converts an RGB input image (`m.jpg`) into grayscale (`gray_output.jpg`) and applies quantization to compare the resulting intensity levels visually.

### Output Preview

| Original Image (`m.jpg`) | Grayscale Output (`gray_output.jpg`) |
| :---: | :---: |
| <img src="Project_2_Black_Photo/m.jpg" width="320" alt="Original Input Image"> | <img src="Project_2_Black_Photo/gray_output.jpg" width="320" alt="Grayscale Output Image"> |

### Quantization Result

### How to Run

```bash
cd Project_2_Black_Photo
python Pro.py
```

---

## Author

**Ahmed Gamal** — Electronics & Communications Engineering Undergraduate, Beni-Suef University\
[GitHub](https://github.com/ahmed2025-wq) · [LinkedIn](https://www.google.com/search?q=https%3A%2F%2Flinkedin.com%2Fin%2Fahmed-gamal-ece)
