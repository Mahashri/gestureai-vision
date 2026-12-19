import cv2
import mediapipe as mp

class HandVision:
    def __init__(self):
        self.hands = mp.solutions.hands.Hands(
            static_image_mode=False, max_num_hands=2, model_complexity=0,
            min_detection_confidence=0.55, min_tracking_confidence=0.5)

    def close(self):
        self.hands.close()

    @staticmethod
    def finger_states(lm, side):
        thumb = lm[4].x < lm[3].x if side == "Right" else lm[4].x > lm[3].x
        return [thumb] + [lm[t].y < lm[t-2].y for t in (8, 12, 16, 20)]

    @staticmethod
    def classify(f, lm):
        thumb, index, middle, ring, pinky = f
        count = sum(f)
        if count == 5: return "Open Palm"
        if count == 0: return "Fist"
        if index and middle and not ring and not pinky: return "Peace"
        if index and not middle and not ring and not pinky: return "Pointing"
        if thumb and not any(f[1:]): return "Thumbs Up" if lm[4].y < lm[3].y else "Thumbs Down"
        d = ((lm[4].x-lm[8].x)**2 + (lm[4].y-lm[8].y)**2)**0.5
        if d < 0.07: return "OK / Pinch"
        if thumb and index and not middle and not ring and not pinky: return "L-shape"
        return "Unknown"

    def process(self, frame):
        result = self.hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        output = []
        for i, hand in enumerate(result.multi_hand_landmarks or []):
            side = "Unknown"
            if result.multi_handedness and i < len(result.multi_handedness):
                side = result.multi_handedness[i].classification[0].label
            lm = hand.landmark
            fingers = self.finger_states(lm, side)
            output.append({"handedness": side, "gesture": self.classify(fingers, lm),
                "finger_count": sum(fingers), "fingers": fingers,
                "landmarks": [{"x": p.x, "y": p.y} for p in lm]})
        return output
