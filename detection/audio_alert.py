import platform

class AudioAlert:

    def play_alert(self, risk_level):

        if risk_level == "HIGH":
            message = "Warning! High road hazard detected."

        elif risk_level == "MEDIUM":
            message = "Caution! Potential road hazard detected."

        else:
            return

        print(message)

        # Windows sound alert
        if platform.system() == "Windows":
            import winsound

            if risk_level == "HIGH":
                winsound.Beep(1200, 700)
            else:
                winsound.Beep(800, 400)