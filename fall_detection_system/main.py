from sensors import BMI323
from filters import KalmanFilter
from detection import FallDetector
from utils import speak
from services import send_alert

sensor = BMI323()
kf = KalmanFilter()
detector = FallDetector()

def get_filtered_magnitude():
    ax, ay, az = sensor.read_accel()
    mag = sensor.magnitude(ax, ay, az)
    return kf.update(mag)

while True:
    fall = detector.detect(get_filtered_magnitude)

    if fall:
        speak("Fall detected. Are you okay?")
        send_alert()
