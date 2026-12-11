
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
    
    images_list_length = len(images_list)

    index = 0
    
    while index < images_list_length:

        image_path = images_list[index]

        annotation_path = annotations_folder / f"{image_path.stem}.txt"

        if not annotation_path.exists():
            print(f"No annotation found for: {image_path.name}")
            index += 1
            continue

        image = cv2.imread(str(image_path))

        if image is None:
            print(f"Could not read image: {image_path}")
            index += 1
            continue

        height, width, _ = image.shape

        with open(annotation_path, "r") as file:
            annotations = file.readlines()
            
        annotations_count = 0
        
        annotation_list = []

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
                str(f"Class: {int(class_id)} ID: {annotations_count + 1}"),
                (x1, max(y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )
            
            annotations_count += 1
            annotation_list.append((int(class_id), x1, y1, x2, y2))
            
        cv2.putText(
            image,
            "R: Delete | N: Next | B: Back | Q: Quit",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 0, 0),
            2
        )
        
        cv2.putText(
            image,
            "1-9: Delete Annotation ID",
            (20, 65),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 0, 0),
            2
        )

        cv2.imshow("Dataset Image Filter", image)
        
        print(f"Annotation_list for {image_path.name}: {annotation_list}")

        key = cv2.waitKey(0) & 0xFF

        if key == ord("r"):

            image_path.unlink()
            annotation_path.unlink()
            index += 1

            print(f"{image_path.name} was removed")
            print(f"{annotation_path.name} was removed")

        elif key == ord("n"):
            index += 1
            continue

        elif key == ord("q"):
            print("Filtering stopped")
            break
        
        elif key == ord("b"):
            if index > 0:
                index -= 1
            else:
                print("Already at the first image. Cannot go back.")
            continue
        
        elif ord("1") <= key <= ord("9"):

            annotation_id_to_remove = int(chr(key)) - 1

            if annotation_id_to_remove < len(annotations):

                annotations.pop(annotation_id_to_remove)

                with open(annotation_path, "w") as file:
                    file.writelines(annotations)

                print(f"Annotation ID {annotation_id_to_remove + 1} removed")

            else:
                print("Annotation ID does not exist")

                continue
        

    cv2.destroyAllWindows()


image_filter(images_folder, annotations_folder)
       
        