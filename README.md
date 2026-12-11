# YOLO Dataset Image Filter

A simple Python tool to review and filter YOLO datasets using OpenCV.

## Features

- Display images with their YOLO bounding boxes.
- Show the class ID and annotation ID of each object.
- Delete individual bounding boxes using their annotation IDs.
- Delete images and their corresponding annotations.
- Navigate through images using keyboard shortcuts.
- Match images and annotations by filename.
- Automatically update annotation IDs after removing bounding boxes.

## Requirements

- Python
- OpenCV

Install the dependency:

```bash
pip install opencv-python
```

## Usage

Run the application from the terminal:

```bash
python main.py --images "PATH_TO_IMAGES" --labels "PATH_TO_LABELS"
```

Example:

```bash
python main.py --images "dataset/images/train" --labels "dataset/labels/train"
```

## Keyboard Controls

| Key | Action |
|---|---|
| 1-9 | Delete the bounding box with the corresponding annotation ID |
| R | Delete image and annotation |
| N | Next image |
| B | Back |
| Q | Quit application |

## Annotation IDs

Each bounding box is assigned an ID based on its position in the annotation file.

For example, if an image contains three bounding boxes:

- ID 1: First annotation.
- ID 2: Second annotation.
- ID 3: Third annotation.

Pressing a number between 1 and 9 removes the corresponding bounding box from the annotation file.

The remaining annotations are saved automatically, and their IDs are updated when the image is displayed again.

**Note:** Annotation IDs are different from YOLO class IDs. Annotation IDs identify individual bounding boxes, while class IDs identify object categories.

## Dataset Structure

```text
YOLO_Dataset/
├── images/
│   └── train/
│       ├── image_001.jpg
│       └── image_002.jpg
│
└── labels/
    └── train/
        ├── image_001.txt
        └── image_002.txt
```

Images and annotations must have matching filenames.

## Technologies

- Python
- OpenCV
- pathlib
- argparse

## Important

Deleting an image also permanently deletes its corresponding annotation file.

Removing a bounding box permanently modifies its annotation file.

Make a backup of your dataset before using the application.