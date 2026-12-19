from ultralytics import YOLO


class RoadObjectDetector:
    def __init__(self):
        # Load a lightweight YOLO model
        self.model = YOLO("yolo11n.pt")

        # Objects relevant to road safety
        self.target_classes = [
            "person",
            "bicycle",
            "car",
            "motorcycle",
            "bus",
            "truck"
        ]

    def detect_objects(self, frame):
        results = self.model(frame, verbose=False)

        detected_objects = []

        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0])
                object_name = self.model.names[class_id]

                if object_name in self.target_classes:
                    detected_objects.append({
                        "object": object_name,
                        "confidence": round(float(box.conf[0]), 2),
                        "box": box.xyxy[0].tolist()
                    })

        return results[0].plot(), detected_objects