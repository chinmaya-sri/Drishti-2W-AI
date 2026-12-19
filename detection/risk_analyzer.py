class RiskAnalyzer:

    def analyze_risk(self, detected_objects, frame_width, frame_height):

        risk_level = "LOW"
        warnings = []

        for obj in detected_objects:
            object_name = obj["object"]
            confidence = obj["confidence"]

            x1, y1, x2, y2 = obj["box"]

            # Calculate the object's position and size
            center_x = (x1 + x2) / 2
            center_y = (y1 + y2) / 2

            object_area = (x2 - x1) * (y2 - y1)
            frame_area = frame_width * frame_height

            size_ratio = object_area / frame_area

            # Basic visual proximity heuristic
            if size_ratio > 0.15:
                risk_level = "HIGH"
                warnings.append(
                    f"Large nearby object detected: {object_name}"
                )

            elif size_ratio > 0.05 and risk_level != "HIGH":
                risk_level = "MEDIUM"
                warnings.append(
                    f"Potential hazard detected: {object_name}"
                )

        return {
            "risk_level": risk_level,
            "warnings": warnings
        }