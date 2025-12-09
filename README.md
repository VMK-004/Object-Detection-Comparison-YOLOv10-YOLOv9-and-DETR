# CS 480 State of the Art Object Detection Comparison

This project compares state-of-the-art object detection models: **YOLOv10**, **YOLOv9**, and **DETR**.

## Overview

We evaluate these models on a small subset of COCO val 2017 dataset, measuring:

- **mAP** (mean Average Precision)
- **Inference time**
- **Sample outputs**

## Project Structure

```
.
├── README.md
├── requirements.txt
├── notebook/
│   └── object_detection_comparison.ipynb
├── data/              # Place COCO subset here
├── outputs/
│   ├── metrics/       # Evaluation metrics
│   └── images/        # Sample detection outputs
```

## Installation

1. Create a virtual environment

   ```bash
   python -m venv venv
   ```

2. Activate it

   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`

3. Install dependencies

   ```bash
   pip install -r requirements.txt
   ```

4. Open the notebook
   ```bash
   jupyter notebook notebook/object_detection_comparison.ipynb
   ```

## Setup COCO Dataset

**Option 1: Use the automated setup script (Recommended)**

```bash
python setup_coco_subset.py
```

This script will:

- Download COCO val 2017 annotations (~250MB)
- Optionally download images (~20GB for full set, or you can download manually)
- Create a subset of 50 random images with matching annotations
- Set up the required directory structure

**Option 2: Manual setup**

1. Download annotations: http://images.cocodataset.org/annotations/annotations_trainval2017.zip
2. Extract and find `instances_val2017.json`
3. Download images: http://images.cocodataset.org/zips/val2017.zip
4. Select 50 random images and create a filtered annotation JSON
5. Place files in `data/coco_subset/` as shown in `data/README.md`

## Usage

1. Set up the COCO dataset (see above)
2. Open and run `notebook/object_detection_comparison.ipynb`

## Educational Use

This code is for educational use in CS 480.
# Object-Detection-Comparison-YOLOv10-YOLOv9-and-DETR
