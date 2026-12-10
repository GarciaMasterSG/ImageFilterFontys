# YOLO Dataset Image Filter

A simple Python tool to review and filter YOLO datasets using OpenCV.

## Features

- Display images with their YOLO bounding boxes.
- Show the class ID of each object.
- Delete images and their corresponding annotations.
- Navigate through images using keyboard shortcuts.
- Match images and annotations by filename.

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
| R | Delete image and annotation |
| N | Next image |
| B | Back |
| Q | Quit application |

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

Make a backup of your dataset before using the application.