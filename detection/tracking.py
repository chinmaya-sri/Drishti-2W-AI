class ObjectTracker:

    def __init__(self):
        self.previous_objects = []

    def update(self, detected_objects):

        current_objects = []

        for obj in detected_objects:
            current_objects.append({
                "object": obj["object"],
                "confidence": obj["confidence"],
                "box": obj["box"]
            })

        self.previous_objects = current_objects

        return current_objects