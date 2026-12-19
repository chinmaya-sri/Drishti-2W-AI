
import cv2

from detection.detector import RoadObjectDetector
from detection.risk_analyzer import RiskAnalyzer
from detection.tracking import ObjectTracker


class VideoProcessor:

    def __init__(self):
        self.detector = RoadObjectDetector()
        self.risk_analyzer = RiskAnalyzer()
        self.tracker = ObjectTracker()

    def process_video(self, video_path):

        cap = cv2.VideoCapture(video_path)

        if not cap.isOpened():
            raise ValueError("Unable to open the uploaded video.")

        total_frames = 0
        processed_frames = 0

        risk_counts = {
            "LOW": 0,
            "MEDIUM": 0,
            "HIGH": 0
        }

        object_counts = {}
        object_confidence_totals = {}
        object_average_confidence = {}

        while True:
            success, frame = cap.read()

            if not success:
                break

            total_frames += 1

            # Process every third frame
            if total_frames % 3 != 0:
                continue

            annotated_frame, detected_objects = (
                self.detector.detect_objects(frame)
            )

            # Count objects and collect confidence values
            for obj in detected_objects:

                object_name = obj["object"]
                confidence = obj["confidence"]

                object_counts[object_name] = (
                    object_counts.get(object_name, 0) + 1
                )

                object_confidence_totals[object_name] = (
                    object_confidence_totals.get(object_name, 0)
                    + confidence
                )

            tracked_objects = self.tracker.update(detected_objects)

            height, width = frame.shape[:2]

            risk_result = self.risk_analyzer.analyze_risk(
                tracked_objects,
                width,
                height
            )

            risk_counts[risk_result["risk_level"]] += 1
            processed_frames += 1

            cv2.imshow(
                "Drishti-2W AI - Video Analysis",
                annotated_frame
            )

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        cap.release()
        cv2.destroyAllWindows()

        # Calculate average confidence for every object category
        for object_name in object_counts:

            object_average_confidence[object_name] = round(
                (
                    object_confidence_totals[object_name]
                    / object_counts[object_name]
                ) * 100,
                2
            )

        # Return all analysis results
        return {
            "total_frames": total_frames,
            "processed_frames": processed_frames,
            "risk_counts": risk_counts,
            "object_counts": object_counts,
            "object_average_confidence": object_average_confidence
        }
