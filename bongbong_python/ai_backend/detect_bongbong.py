from ultralytics import YOLO
from ultralytics.utils.plotting import Annotator
from datetime import datetime
from pytz import timezone
import cv2
import sys

def do_detect(image_path):
    now = datetime.now(timezone('Asia/Seoul')).timestamp()

    model = YOLO("yolo11n.pt")
    results = model(image_path)
    image = cv2.imread(image_path)

    for r in results:            
        annotator = Annotator(image)
        
        boxes = r.boxes
        for box in boxes:
            b = box.xyxy[0]
            c = box.cls
            if (model.names[int(c)] == 'dog' or model.names[int(c)] == 'cat'):
                annotator.box_label(b, model.names[int(c)])
            
    image = annotator.result()  
    output_path = f'/images/{now}_detect.jpg'
    output_filename = f'{now}_detect.jpg'
    cv2.imwrite(output_path, image)

    print(f"Saved image with bounding boxes to {output_path}")

    return output_filename

if __name__ == '__main__':
    image_path = sys.argv[1]
    do_detect(image_path)