"""
Helper script to download and prepare a COCO val 2017 subset for evaluation.

This script will:
1. Download COCO val 2017 annotations
2. Download COCO val 2017 images (or a subset)
3. Create a filtered annotation file for 50 random images
"""

import os
import json
import random
import urllib.request
import zipfile
import shutil
from pathlib import Path

# Configuration
ANNOTATIONS_URL = "http://images.cocodataset.org/annotations/annotations_trainval2017.zip"
IMAGES_URL = "http://images.cocodataset.org/zips/val2017.zip"
SUBSET_SIZE = 50

# Paths
DATA_DIR = Path("data")
COCO_SUBSET_DIR = DATA_DIR / "coco_subset"
IMAGES_DIR = COCO_SUBSET_DIR / "images"
ANNOTATIONS_FILE = COCO_SUBSET_DIR / "instances.json"
TEMP_DIR = Path("temp_coco_download")

def download_file(url, dest_path):
    """Download a file from URL to destination path."""
    print(f"Downloading {url}...")
    print(f"This may take several minutes. File size: ~800MB for images, ~250MB for annotations")
    
    def show_progress(block_num, block_size, total_size):
        downloaded = block_num * block_size
        percent = min(downloaded * 100 / total_size, 100)
        print(f"\rProgress: {percent:.1f}%", end="", flush=True)
    
    urllib.request.urlretrieve(url, dest_path, show_progress)
    print("\nDownload complete!")

def extract_zip(zip_path, extract_to):
    """Extract a zip file to a directory."""
    print(f"Extracting {zip_path}...")
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_to)
    print("Extraction complete!")

def create_subset():
    """Create a COCO subset with 50 random images."""
    print("\n" + "="*60)
    print("COCO Dataset Subset Setup")
    print("="*60)
    
    # Create directories
    COCO_SUBSET_DIR.mkdir(parents=True, exist_ok=True)
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    TEMP_DIR.mkdir(parents=True, exist_ok=True)
    
    # Step 1: Download annotations
    annotations_zip = TEMP_DIR / "annotations.zip"
    if not annotations_zip.exists():
        print("\n[Step 1/4] Downloading COCO annotations...")
        try:
            download_file(ANNOTATIONS_URL, annotations_zip)
        except Exception as e:
            print(f"Error downloading annotations: {e}")
            print("\nPlease download manually from:")
            print(ANNOTATIONS_URL)
            return False
    else:
        print("\n[Step 1/4] Annotations zip already exists, skipping download.")
    
    # Extract annotations
    annotations_extracted = TEMP_DIR / "annotations"
    if not (annotations_extracted / "instances_val2017.json").exists():
        print("\n[Step 2/4] Extracting annotations...")
        extract_zip(annotations_zip, TEMP_DIR)
    
    full_annotations_path = annotations_extracted / "instances_val2017.json"
    if not full_annotations_path.exists():
        # Try alternative path
        full_annotations_path = TEMP_DIR / "annotations_trainval2017" / "annotations" / "instances_val2017.json"
    
    if not full_annotations_path.exists():
        print(f"\nError: Could not find instances_val2017.json in extracted files.")
        print("Please extract the annotations zip manually and place instances_val2017.json in temp_coco_download/")
        return False
    
    # Load full annotations
    print("\nLoading full annotations...")
    with open(full_annotations_path, 'r') as f:
        coco_data = json.load(f)
    
    # Step 2: Download images (or use existing)
    images_zip = TEMP_DIR / "val2017.zip"
    val2017_dir = TEMP_DIR / "val2017"
    
    if not val2017_dir.exists() or len(list(val2017_dir.glob("*.jpg"))) == 0:
        if not images_zip.exists():
            print("\n[Step 3/4] Downloading COCO val 2017 images...")
            print("WARNING: This is a large download (~20GB).")
            # Auto-proceed if running non-interactively (user already confirmed)
            try:
                response = input("Do you want to download the full val2017 images? (yes/no): ")
            except EOFError:
                # Non-interactive mode - proceed with download
                response = "yes"
                print("Non-interactive mode detected. Proceeding with download...")
            if response.lower() != 'yes':
                print("\nYou can download manually from:")
                print(IMAGES_URL)
                print("\nOr use a smaller subset. For now, we'll create the annotation subset.")
                print("You can copy images manually later.")
            else:
                try:
                    download_file(IMAGES_URL, images_zip)
                    print("\nExtracting images (this may take a while)...")
                    extract_zip(images_zip, TEMP_DIR)
                except Exception as e:
                    print(f"Error downloading images: {e}")
                    print("You can download manually and extract to temp_coco_download/val2017/")
        else:
            print("\n[Step 3/4] Images zip exists, extracting...")
            extract_zip(images_zip, TEMP_DIR)
    else:
        print("\n[Step 3/4] Images already extracted.")
    
    # Step 3: Select random subset of images
    print("\n[Step 4/4] Creating subset of 50 random images...")
    
    all_image_ids = coco_data['images']
    if len(all_image_ids) < SUBSET_SIZE:
        print(f"Warning: Only {len(all_image_ids)} images available, using all of them.")
        selected_image_ids = [img['id'] for img in all_image_ids]
    else:
        selected_images = random.sample(all_image_ids, SUBSET_SIZE)
        selected_image_ids = [img['id'] for img in selected_images]
    
    # Filter annotations
    subset_images = [img for img in coco_data['images'] if img['id'] in selected_image_ids]
    subset_annotations = [ann for ann in coco_data['annotations'] if ann['image_id'] in selected_image_ids]
    
    # Create subset JSON
    subset_data = {
        'info': coco_data['info'],
        'licenses': coco_data['licenses'],
        'categories': coco_data['categories'],
        'images': subset_images,
        'annotations': subset_annotations
    }
    
    # Save subset annotations
    with open(ANNOTATIONS_FILE, 'w') as f:
        json.dump(subset_data, f)
    print(f"Saved subset annotations to {ANNOTATIONS_FILE}")
    
    # Copy selected images
    print("\nCopying selected images...")
    copied_count = 0
    for img_info in subset_images:
        src_path = val2017_dir / img_info['file_name']
        if src_path.exists():
            dst_path = IMAGES_DIR / img_info['file_name']
            shutil.copy2(src_path, dst_path)
            copied_count += 1
        else:
            print(f"Warning: Image not found: {src_path}")
    
    print(f"\n{'='*60}")
    print("Setup Complete!")
    print(f"{'='*60}")
    print(f"[OK] Copied {copied_count} images to {IMAGES_DIR}")
    print(f"[OK] Created annotation file: {ANNOTATIONS_FILE}")
    print(f"\nYou can now run the notebook!")
    
    if copied_count < SUBSET_SIZE:
        print(f"\n⚠ Warning: Only {copied_count}/{SUBSET_SIZE} images were copied.")
        print("Make sure the val2017 images are extracted to temp_coco_download/val2017/")
    
    # Cleanup option
    try:
        response = input("\nDelete temporary download files? (yes/no): ")
    except EOFError:
        # Non-interactive mode - keep files
        response = "no"
        print("Non-interactive mode detected. Keeping temporary files.")
    if response.lower() == 'yes':
        print("Cleaning up...")
        if TEMP_DIR.exists():
            shutil.rmtree(TEMP_DIR)
        print("Cleanup complete!")
    
    return True

if __name__ == "__main__":
    try:
        create_subset()
    except KeyboardInterrupt:
        print("\n\nSetup cancelled by user.")
    except Exception as e:
        print(f"\n\nError: {e}")
        import traceback
        traceback.print_exc()

