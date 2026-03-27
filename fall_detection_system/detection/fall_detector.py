import time
from config.config import LOW_THRESHOLD, HIGH_THRESHOLD, INACTIVITY_TIME

class FallDetector:
    def detect(self, get_magnitude):
        A = get_magnitude()

        if A < LOW_THRESHOLD:
            print("Free fall detected")

            time.sleep(0.2)
            A = get_magnitude()

            if A > HIGH_THRESHOLD:
                print("Impact detected")

                start = time.time()
                while time.time() - start < INACTIVITY_TIME:
                    A = get_magnitude()
                    if A > LOW_THRESHOLD:
                        return False

                print("FALL CONFIRMED 🚨")
                return True

        return False
