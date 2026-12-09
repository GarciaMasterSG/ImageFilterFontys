
import cv2
from pathlib import Path
import argparse

parser = argparse.ArgumentParser(description="Filter images based on annotations")

parser.add_argument(
    "--images",
    required=True,
    type=str,
    help="Path to the folder containing images"
)

parser.add_argument(
    "--labels",
    required=True,
    type=str,
    help="Path to the folder containing annotations"
)

args = parser.parse_args()

images_folder = args.images
annotations_folder = args.labels


def image_filter(images_folder, annotations_folder):

    if not isinstance(images_folder, str):
        print(f"{images_folder} is not a string")
        return

    if not isinstance(annotations_folder, str):
        print(f"{annotations_folder} is not a string")
        return

    images_folder = Path(images_folder)
    annotations_folder = Path(annotations_folder)

    images_list = sorted(images_folder.glob("*"))

    for image_path in images_list:

        annotation_path = annotations_folder / f"{image_path.stem}.txt"

        if not annotation_path.exists():
            print(f"No annotation found for: {image_path.name}")
            continue

        image = cv2.imread(str(image_path))

        if image is None:
            print(f"Could not read image: {image_path}")
            continue

        height, width, _ = image.shape

        with open(annotation_path, "r") as file:
            annotations = file.readlines()

        for annotation in annotations:

            values = annotation.split()

            if len(values) != 5:
                continue

            class_id, x_center, y_center, box_width, box_height = map(float, values)

            x_center *= width
            y_center *= height
            box_width *= width
            box_height *= height

            x1 = int(x_center - box_width / 2)
            y1 = int(y_center - box_height / 2)

            x2 = int(x_center + box_width / 2)
            y2 = int(y_center + box_height / 2)

            cv2.rectangle(
                image,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.putText(
                image,
                str(int(class_id)),
                (x1, max(y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

        cv2.putText(
            image,
            "R: Delete | N: Next | Q: Quit",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 0, 0),
            2
        )

        cv2.imshow("Dataset Image Filter", image)

        key = cv2.waitKey(0) & 0xFF

        if key == ord("r"):

            image_path.unlink()
            annotation_path.unlink()

            print(f"{image_path.name} was removed")
            print(f"{annotation_path.name} was removed")

        elif key == ord("n"):
            continue

        elif key == ord("q"):
            print("Filtering stopped")
            break

    cv2.destroyAllWindows()


image_filter(images_folder, annotations_folder)
       
        