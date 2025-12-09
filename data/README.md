# COCO Dataset Setup

This directory should contain a subset of the COCO val 2017 dataset.

## Required Files

1. **`coco_subset/instances.json`** - COCO format annotation file
2. **`coco_subset/images/`** - Directory containing the images

## How to Get the COCO Dataset

### Option 1: Download Full Dataset and Create Subset

1. **Download annotations:**
   - URL: http://images.cocodataset.org/annotations/annotations_trainval2017.zip
   - Extract and find `annotations/instances_val2017.json`

2. **Download images:**
   - URL: http://images.cocodataset.org/zips/val2017.zip
   - Extract to a temporary location

3. **Create a subset (50 images):**
   - Select 50 random images from `val2017/`
   - Copy them to `data/coco_subset/images/`
   - Create a subset of `instances_val2017.json` containing only annotations for those 50 images
   - Save as `data/coco_subset/instances.json`

### Option 2: Use a Pre-made Subset

If you have access to a pre-made COCO subset, place:
- The annotation JSON file at: `data/coco_subset/instances.json`
- The images in: `data/coco_subset/images/`

## Directory Structure

```
data/
└── coco_subset/
    ├── instances.json
    └── images/
        ├── 000000000139.jpg
        ├── 000000000285.jpg
        └── ... (50 images total)
```

## Notes

- The notebook limits evaluation to 50 images for faster processing
- Ensure image file names in `instances.json` match the actual image files
- The annotation file must be in COCO format

