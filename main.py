#   for normal emoji visibility


# import cv2
# from deepface import DeepFace
# from collections import deque, Counter
# import os

# emotion_history = deque(maxlen=15)
# display_emotion = "neutral"
# frame_count = 0

# emoji_files = {
#     "happy": "emojis/happy.png",
#     "sad": "emojis/sad.png",
#     "angry": "emojis/angry.png",
#     "surprise": "emojis/surprise.png",
#     "neutral": "emojis/neutral.png",
#     "fear": "emojis/fear.png",
#     "disgust": "emojis/disgust.png"
# }

# cap = cv2.VideoCapture(0)


# def overlay_png(background, overlay, x, y):
#     h, w = overlay.shape[:2]

#     if x + w > background.shape[1]:
#         w = background.shape[1] - x

#     if y + h > background.shape[0]:
#         h = background.shape[0] - y

#     overlay = overlay[:h, :w]

#     if overlay.shape[2] < 4:
#         return background

#     alpha = overlay[:, :, 3] / 255.0

#     for c in range(3):
#         background[y:y+h, x:x+w, c] = (
#             alpha * overlay[:, :, c]
#             + (1 - alpha) * background[y:y+h, x:x+w, c]
#         )

#     return background


# while True:
#     ret, frame = cap.read()

#     if not ret:
#         break

#     frame_count += 1

#     try:
#         if frame_count % 5 == 0:

#             result = DeepFace.analyze(
#                 frame,
#                 actions=["emotion"],
#                 enforce_detection=False,
#                 silent=True
#             )

#             current_emotion = result[0]["dominant_emotion"]

#             emotion_history.append(current_emotion)

#             display_emotion = Counter(
#                 emotion_history
#             ).most_common(1)[0][0]

#     except Exception as e:
#         print("Error:", e)

#     emoji_path = emoji_files.get(display_emotion)

#     if emoji_path and os.path.exists(emoji_path):

#         emoji = cv2.imread(
#             emoji_path,
#             cv2.IMREAD_UNCHANGED
#         )

#         emoji = cv2.resize(
#             emoji,
#             (130, 130)
#         )

#         frame = overlay_png(
#             frame,
#             emoji,
#             20,
#             20
#         )

#     cv2.putText(
#     frame,
#     display_emotion.upper(),
#     (160, 95),
#     cv2.FONT_HERSHEY_SIMPLEX,
#     1.8,
#     (255, 255, 255),
#     6,
#     cv2.LINE_AA
# )

#     cv2.putText(
#     frame,
#     display_emotion.upper(),
#     (160, 95),
#     cv2.FONT_HERSHEY_SIMPLEX,
#     1.8,
#     (0, 0, 0),
#     3,
#     cv2.LINE_AA
# )
#     cv2.imshow(
#         "Emotion Detector",
#         frame
#     )

#     if cv2.waitKey(1) & 0xFF == ord("q"):
#         break

# cap.release()
# cv2.destroyAllWindows()







#   shows confidence score



# import cv2
# from deepface import DeepFace
# from collections import deque, Counter
# import os

# emotion_history = deque(maxlen=15)
# display_emotion = "neutral"
# display_confidence = 0.0
# frame_count = 0

# emoji_files = {
#     "happy": "emojis/happy.png",
#     "sad": "emojis/sad.png",
#     "angry": "emojis/angry.png",
#     "surprise": "emojis/surprise.png",
#     "neutral": "emojis/neutral.png",
#     "fear": "emojis/fear.png",
#     "disgust": "emojis/disgust.png"
# }

# cap = cv2.VideoCapture(0)


# def overlay_png(background, overlay, x, y):
#     h, w = overlay.shape[:2]

#     if x + w > background.shape[1]:
#         w = background.shape[1] - x

#     if y + h > background.shape[0]:
#         h = background.shape[0] - y

#     overlay = overlay[:h, :w]

#     if overlay.shape[2] < 4:
#         return background

#     alpha = overlay[:, :, 3] / 255.0

#     for c in range(3):
#         background[y:y+h, x:x+w, c] = (
#             alpha * overlay[:, :, c]
#             + (1 - alpha) * background[y:y+h, x:x+w, c]
#         )

#     return background


# while True:
#     ret, frame = cap.read()

#     if not ret:
#         break

#     frame_count += 1

#     try:
#         if frame_count % 5 == 0:

#             result = DeepFace.analyze(
#                 frame,
#                 actions=["emotion"],
#                 enforce_detection=False,
#                 silent=True
#             )

#             current_emotion = result[0]["dominant_emotion"]
#             current_confidence = result[0]["emotion"][current_emotion]

#             emotion_history.append(
#                 (current_emotion, current_confidence)
#             )

#             display_emotion = Counter(
#                 [emotion for emotion, score in emotion_history]
#             ).most_common(1)[0][0]

#             matching_scores = [
#                 score
#                 for emotion, score in emotion_history
#                 if emotion == display_emotion
#             ]

#             display_confidence = (
#                 sum(matching_scores) / len(matching_scores)
#             )

#     except Exception as e:
#         print("Error:", e)

#     emoji_path = emoji_files.get(display_emotion)

#     if emoji_path and os.path.exists(emoji_path):

#         emoji = cv2.imread(
#             emoji_path,
#             cv2.IMREAD_UNCHANGED
#         )

#         # Slightly larger emoji
#         emoji = cv2.resize(
#             emoji,
#             (140, 140)
#         )

#         frame = overlay_png(
#             frame,
#             emoji,
#             20,
#             20
#         )

#     # Emotion text (Indigo)
#     cv2.putText(
#         frame,
#         display_emotion.upper(),
#         (180, 75),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         1.2,
#         (75, 0, 130),   # Indigo (BGR)
#         3,
#         cv2.LINE_AA
#     )

#     # Confidence text (Dark Green)
#     confidence_text = f"Confidence: {display_confidence:.1f}%"

#     cv2.putText(
#         frame,
#         confidence_text,
#         (180, 120),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         0.9,
#         (0, 100, 0),    # Dark Green (BGR)
#         2,
#         cv2.LINE_AA
#     )

#     cv2.imshow(
#         "Emotion Detector",
#         frame
#     )

#     if cv2.waitKey(1) & 0xFF == ord("q"):
#         break

# cap.release()
# cv2.destroyAllWindows()







# gives confidence score and emoji 



# import cv2
# from deepface import DeepFace
# from collections import deque, Counter
# import os

# emotion_history = deque(maxlen=15)
# display_emotion = "neutral"
# display_confidence = 0.0
# frame_count = 0

# emoji_files = {
#     "happy": "emojis/happy.png",
#     "sad": "emojis/sad.png",
#     "angry": "emojis/angry.png",
#     "surprise": "emojis/surprise.png",
#     "neutral": "emojis/neutral.png",
#     "fear": "emojis/fear.png",
#     "disgust": "emojis/disgust.png"
# }

# cap = cv2.VideoCapture(0)

# face_cascade = cv2.CascadeClassifier(
#     cv2.data.haarcascades +
#     "haarcascade_frontalface_default.xml"
# )


# def overlay_png(background, overlay, x, y):
#     h, w = overlay.shape[:2]

#     if x < 0:
#         overlay = overlay[:, abs(x):]
#         w = overlay.shape[1]
#         x = 0

#     if y < 0:
#         overlay = overlay[abs(y):, :]
#         h = overlay.shape[0]
#         y = 0

#     if x + w > background.shape[1]:
#         overlay = overlay[:, :background.shape[1] - x]
#         w = overlay.shape[1]

#     if y + h > background.shape[0]:
#         overlay = overlay[:background.shape[0] - y, :]
#         h = overlay.shape[0]

#     if h <= 0 or w <= 0:
#         return background

#     if overlay.shape[2] < 4:
#         return background

#     alpha = overlay[:, :, 3] / 255.0

#     for c in range(3):
#         background[y:y+h, x:x+w, c] = (
#             alpha * overlay[:, :, c]
#             + (1 - alpha) * background[y:y+h, x:x+w, c]
#         )

#     return background


# while True:
#     ret, frame = cap.read()

#     if not ret:
#         break

#     frame_count += 1

#     try:
#         if frame_count % 5 == 0:

#             result = DeepFace.analyze(
#                 frame,
#                 actions=["emotion"],
#                 enforce_detection=False,
#                 silent=True
#             )

#             current_emotion = result[0]["dominant_emotion"]
#             current_confidence = result[0]["emotion"][current_emotion]

#             emotion_history.append(
#                 (current_emotion, current_confidence)
#             )

#             display_emotion = Counter(
#                 [e[0] for e in emotion_history]
#             ).most_common(1)[0][0]

#             matching_scores = [
#                 score
#                 for emo, score in emotion_history
#                 if emo == display_emotion
#             ]

#             display_confidence = (
#                 sum(matching_scores) /
#                 len(matching_scores)
#             )

#     except Exception as e:
#         print("Error:", e)

#     gray = cv2.cvtColor(
#         frame,
#         cv2.COLOR_BGR2GRAY
#     )

#     faces = face_cascade.detectMultiScale(
#         gray,
#         scaleFactor=1.1,
#         minNeighbors=5,
#         minSize=(80, 80)
#     )

#     emoji_path = emoji_files.get(display_emotion)

#     if (
#         emoji_path
#         and os.path.exists(emoji_path)
#         and len(faces) > 0
#     ):

#         emoji = cv2.imread(
#             emoji_path,
#             cv2.IMREAD_UNCHANGED
#         )

#         x, y, w, h = faces[0]

#         # Emoji covers face
#         emoji_size = int(max(w, h) * 1.5)

#         emoji = cv2.resize(
#             emoji,
#             (emoji_size, emoji_size)
#         )

#         emoji_x = x + w // 2 - emoji_size // 2
#         emoji_y = y + h // 2 - emoji_size // 2

#         frame = overlay_png(
#             frame,
#             emoji,
#             emoji_x,
#             emoji_y
#         )

#     # Confidence Score Only
#     confidence_text = f"Confidence: {display_confidence:.1f}%"

#     cv2.putText(
#         frame,
#         confidence_text,
#         (20, frame.shape[0] - 25),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         1.0,
#         (0, 0, 0),
#         4,
#         cv2.LINE_AA
#     )

#     cv2.putText(
#         frame,
#         confidence_text,
#         (20, frame.shape[0] - 25),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         1.0,
#         (0, 100, 0),
#         2,
#         cv2.LINE_AA
#     )

#     cv2.imshow(
#         "Emotion Detector",
#         frame
#     )

#     if cv2.waitKey(1) & 0xFF == ord("q"):
#         break

# cap.release()
# cv2.destroyAllWindows()








# gives the emotion history with emoji and score




# import cv2
# from deepface import DeepFace
# from collections import deque, Counter
# import os

# emotion_history = deque(maxlen=15)
# display_emotion = "neutral"
# display_confidence = 0.0
# frame_count = 0

# # For emotion timeline/history
# emotion_timeline = []
# last_added_emotion = ""

# emoji_files = {
#     "happy": "emojis/happy.png",
#     "sad": "emojis/sad.png",
#     "angry": "emojis/angry.png",
#     "surprise": "emojis/surprise.png",
#     "neutral": "emojis/neutral.png",
#     "fear": "emojis/fear.png",
#     "disgust": "emojis/disgust.png"
# }

# cap = cv2.VideoCapture(0)

# face_cascade = cv2.CascadeClassifier(
#     cv2.data.haarcascades +
#     "haarcascade_frontalface_default.xml"
# )


# def overlay_png(background, overlay, x, y):
#     h, w = overlay.shape[:2]

#     if x < 0:
#         overlay = overlay[:, abs(x):]
#         w = overlay.shape[1]
#         x = 0

#     if y < 0:
#         overlay = overlay[abs(y):, :]
#         h = overlay.shape[0]
#         y = 0

#     if x + w > background.shape[1]:
#         overlay = overlay[:, :background.shape[1] - x]
#         w = overlay.shape[1]

#     if y + h > background.shape[0]:
#         overlay = overlay[:background.shape[0] - y, :]
#         h = overlay.shape[0]

#     if h <= 0 or w <= 0:
#         return background

#     if overlay.shape[2] < 4:
#         return background

#     alpha = overlay[:, :, 3] / 255.0

#     for c in range(3):
#         background[y:y+h, x:x+w, c] = (
#             alpha * overlay[:, :, c]
#             + (1 - alpha) * background[y:y+h, x:x+w, c]
#         )

#     return background


# while True:
#     ret, frame = cap.read()

#     if not ret:
#         break

#     frame_count += 1

#     try:
#         if frame_count % 5 == 0:

#             result = DeepFace.analyze(
#                 frame,
#                 actions=["emotion"],
#                 enforce_detection=False,
#                 silent=True
#             )

#             current_emotion = result[0]["dominant_emotion"]
#             current_confidence = result[0]["emotion"][current_emotion]

#             emotion_history.append(
#                 (current_emotion, current_confidence)
#             )

#             display_emotion = Counter(
#                 [e[0] for e in emotion_history]
#             ).most_common(1)[0][0]

#             matching_scores = [
#                 score
#                 for emo, score in emotion_history
#                 if emo == display_emotion
#             ]

#             display_confidence = (
#                 sum(matching_scores) /
#                 len(matching_scores)
#             )

#             # Add to timeline only if emotion changes
#             if display_emotion != last_added_emotion:
#                 emotion_timeline.append(display_emotion)
#                 last_added_emotion = display_emotion

#             # Keep only latest 8 emotions
#             emotion_timeline = emotion_timeline[-8:]

#     except Exception as e:
#         print("Error:", e)

#     gray = cv2.cvtColor(
#         frame,
#         cv2.COLOR_BGR2GRAY
#     )

#     faces = face_cascade.detectMultiScale(
#         gray,
#         scaleFactor=1.1,
#         minNeighbors=5,
#         minSize=(80, 80)
#     )

#     emoji_path = emoji_files.get(display_emotion)

#     if (
#         emoji_path
#         and os.path.exists(emoji_path)
#         and len(faces) > 0
#     ):

#         emoji = cv2.imread(
#             emoji_path,
#             cv2.IMREAD_UNCHANGED
#         )

#         x, y, w, h = faces[0]

#         # Emoji covers face
#         emoji_size = int(max(w, h) * 1.5)

#         emoji = cv2.resize(
#             emoji,
#             (emoji_size, emoji_size)
#         )

#         emoji_x = x + w // 2 - emoji_size // 2
#         emoji_y = y + h // 2 - emoji_size // 2

#         frame = overlay_png(
#             frame,
#             emoji,
#             emoji_x,
#             emoji_y
#         )

#     # Confidence Score
#     confidence_text = f"Confidence: {display_confidence:.1f}%"

#     cv2.putText(
#         frame,
#         confidence_text,
#         (20, frame.shape[0] - 60),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         0.8,
#         (0, 0, 0),
#         4,
#         cv2.LINE_AA
#     )

#     cv2.putText(
#         frame,
#         confidence_text,
#         (20, frame.shape[0] - 60),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         0.8,
#         (0, 100, 0),
#         2,
#         cv2.LINE_AA
#     )

#     # Emotion History
#     history_text = " -> ".join(emotion_timeline)

#     cv2.putText(
#         frame,
#         history_text,
#         (20, frame.shape[0] - 20),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         0.7,
#         (0, 0, 0),
#         4,
#         cv2.LINE_AA
#     )

#     cv2.putText(
#         frame,
#         history_text,
#         (20, frame.shape[0] - 20),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         0.7,
#         (255, 140, 0),
#         2,
#         cv2.LINE_AA
#     )

#     cv2.imshow(
#         "Emotion Detector",
#         frame
#     )

#     if cv2.waitKey(1) & 0xFF == ord("q"):
#         break

# cap.release()
# cv2.destroyAllWindows()






# mood analytics dashboard in terminal

# import cv2
# from deepface import DeepFace
# from collections import deque, Counter
# import os

# emotion_history = deque(maxlen=15)
# display_emotion = "neutral"
# display_confidence = 0.0
# frame_count = 0

# # For emotion timeline/history
# emotion_timeline = []
# emotion_counts = {
#     "happy": 0,
#     "sad": 0,
#     "angry": 0,
#     "surprise": 0,
#     "neutral": 0,
#     "fear": 0,
#     "disgust": 0
# }
# last_added_emotion = ""

# emoji_files = {
#     "happy": "emojis/happy.png",
#     "sad": "emojis/sad.png",
#     "angry": "emojis/angry.png",
#     "surprise": "emojis/surprise.png",
#     "neutral": "emojis/neutral.png",
#     "fear": "emojis/fear.png",
#     "disgust": "emojis/disgust.png"
# }

# cap = cv2.VideoCapture(0)

# face_cascade = cv2.CascadeClassifier(
#     cv2.data.haarcascades +
#     "haarcascade_frontalface_default.xml"
# )


# def overlay_png(background, overlay, x, y):
#     h, w = overlay.shape[:2]

#     if x < 0:
#         overlay = overlay[:, abs(x):]
#         w = overlay.shape[1]
#         x = 0

#     if y < 0:
#         overlay = overlay[abs(y):, :]
#         h = overlay.shape[0]
#         y = 0

#     if x + w > background.shape[1]:
#         overlay = overlay[:, :background.shape[1] - x]
#         w = overlay.shape[1]

#     if y + h > background.shape[0]:
#         overlay = overlay[:background.shape[0] - y, :]
#         h = overlay.shape[0]

#     if h <= 0 or w <= 0:
#         return background

#     if overlay.shape[2] < 4:
#         return background

#     alpha = overlay[:, :, 3] / 255.0

#     for c in range(3):
#         background[y:y+h, x:x+w, c] = (
#             alpha * overlay[:, :, c]
#             + (1 - alpha) * background[y:y+h, x:x+w, c]
#         )

#     return background


# while True:
#     ret, frame = cap.read()

#     if not ret:
#         break

#     frame_count += 1

#     try:
#         if frame_count % 5 == 0:

#             result = DeepFace.analyze(
#                 frame,
#                 actions=["emotion"],
#                 enforce_detection=False,
#                 silent=True
#             )

#             current_emotion = result[0]["dominant_emotion"]
#             current_confidence = result[0]["emotion"][current_emotion]

#             emotion_history.append(
#                 (current_emotion, current_confidence)
#             )

#             display_emotion = Counter(
#                 [e[0] for e in emotion_history]
#             ).most_common(1)[0][0]
#             emotion_counts[display_emotion] += 1

#             matching_scores = [
#                 score
#                 for emo, score in emotion_history
#                 if emo == display_emotion
#             ]

#             display_confidence = (
#                 sum(matching_scores) /
#                 len(matching_scores)
#             )

#             # Add to timeline only if emotion changes
#             if display_emotion != last_added_emotion:
#                 emotion_timeline.append(display_emotion)
#                 last_added_emotion = display_emotion

#             # Keep only latest 8 emotions
#             emotion_timeline = emotion_timeline[-8:]

#     except Exception as e:
#         print("Error:", e)

#     gray = cv2.cvtColor(
#         frame,
#         cv2.COLOR_BGR2GRAY
#     )

#     faces = face_cascade.detectMultiScale(
#         gray,
#         scaleFactor=1.1,
#         minNeighbors=5,
#         minSize=(80, 80)
#     )

#     emoji_path = emoji_files.get(display_emotion)

#     if (
#         emoji_path
#         and os.path.exists(emoji_path)
#         and len(faces) > 0
#     ):

#         emoji = cv2.imread(
#             emoji_path,
#             cv2.IMREAD_UNCHANGED
#         )

#         x, y, w, h = faces[0]

#         # Emoji covers face
#         emoji_size = int(max(w, h) * 1.5)

#         emoji = cv2.resize(
#             emoji,
#             (emoji_size, emoji_size)
#         )

#         emoji_x = x + w // 2 - emoji_size // 2
#         emoji_y = y + h // 2 - emoji_size // 2

#         frame = overlay_png(
#             frame,
#             emoji,
#             emoji_x,
#             emoji_y
#         )

#     # Confidence Score
#     confidence_text = f"Confidence: {display_confidence:.1f}%"

#     cv2.putText(
#         frame,
#         confidence_text,
#         (20, frame.shape[0] - 60),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         0.8,
#         (0, 0, 0),
#         4,
#         cv2.LINE_AA
#     )

#     cv2.putText(
#         frame,
#         confidence_text,
#         (20, frame.shape[0] - 60),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         0.8,
#         (0, 100, 0),
#         2,
#         cv2.LINE_AA
#     )

#     # Emotion History
#     history_text = " -> ".join(emotion_timeline)

#     cv2.putText(
#         frame,
#         history_text,
#         (20, frame.shape[0] - 20),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         0.7,
#         (0, 0, 0),
#         4,
#         cv2.LINE_AA
#     )

#     cv2.putText(
#         frame,
#         history_text,
#         (20, frame.shape[0] - 20),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         0.7,
#         (255, 140, 0),
#         2,
#         cv2.LINE_AA
#     )

#     cv2.imshow(
#         "Emotion Detector",
#         frame
#     )

#     key = cv2.waitKey(1) & 0xFF

#     if key == ord("q"):
#         break

# print("\n")
# print("=" * 45)
# print("         MOOD ANALYTICS DASHBOARD")
# print("=" * 45)

# total = sum(emotion_counts.values())

# if total > 0:

#     for emotion, count in sorted(
#         emotion_counts.items(),
#         key=lambda x: x[1],
#         reverse=True
#     ):

#         percentage = (count / total) * 100

#         if percentage > 0:
#             print(
#                 f"{emotion.capitalize():<10}: "
#                 f"{percentage:.1f}%"
#             )

#     dominant_mood = max(
#         emotion_counts,
#         key=emotion_counts.get
#     )

#     print("\nDominant Mood:", dominant_mood.capitalize())

# print("=" * 45)
# cap.release()
# cv2.destroyAllWindows()







# dashboard on another page not on terminal



import cv2
import numpy as np
from deepface import DeepFace
from collections import deque, Counter
import os

emotion_history = deque(maxlen=15)
display_emotion = "neutral"
display_confidence = 0.0
frame_count = 0

# For emotion timeline/history
emotion_timeline = []
emotion_counts = {
    "happy": 0,
    "sad": 0,
    "angry": 0,
    "surprise": 0,
    "neutral": 0,
    "fear": 0,
    "disgust": 0
}
last_added_emotion = ""

emoji_files = {
    "happy": "emojis/happy.png",
    "sad": "emojis/sad.png",
    "angry": "emojis/angry.png",
    "surprise": "emojis/surprise.png",
    "neutral": "emojis/neutral.png",
    "fear": "emojis/fear.png",
    "disgust": "emojis/disgust.png"
}

cap = cv2.VideoCapture(0)

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)


def overlay_png(background, overlay, x, y):
    h, w = overlay.shape[:2]

    if x < 0:
        overlay = overlay[:, abs(x):]
        w = overlay.shape[1]
        x = 0

    if y < 0:
        overlay = overlay[abs(y):, :]
        h = overlay.shape[0]
        y = 0

    if x + w > background.shape[1]:
        overlay = overlay[:, :background.shape[1] - x]
        w = overlay.shape[1]

    if y + h > background.shape[0]:
        overlay = overlay[:background.shape[0] - y, :]
        h = overlay.shape[0]

    if h <= 0 or w <= 0:
        return background

    if overlay.shape[2] < 4:
        return background

    alpha = overlay[:, :, 3] / 255.0

    for c in range(3):
        background[y:y+h, x:x+w, c] = (
            alpha * overlay[:, :, c]
            + (1 - alpha) * background[y:y+h, x:x+w, c]
        )

    return background


while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame_count += 1

    try:
        if frame_count % 5 == 0:

            result = DeepFace.analyze(
                frame,
                actions=["emotion"],
                enforce_detection=False,
                silent=True
            )

            current_emotion = result[0]["dominant_emotion"]
            current_confidence = result[0]["emotion"][current_emotion]

            emotion_history.append(
                (current_emotion, current_confidence)
            )

            display_emotion = Counter(
                [e[0] for e in emotion_history]
            ).most_common(1)[0][0]
            emotion_counts[display_emotion] += 1

            matching_scores = [
                score
                for emo, score in emotion_history
                if emo == display_emotion
            ]

            display_confidence = (
                sum(matching_scores) /
                len(matching_scores)
            )

            # Add to timeline only if emotion changes
            if display_emotion != last_added_emotion:
                emotion_timeline.append(display_emotion)
                last_added_emotion = display_emotion

            # Keep only latest 8 emotions
            emotion_timeline = emotion_timeline[-8:]

    except Exception as e:
        print("Error:", e)

    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(80, 80)
    )

    emoji_path = emoji_files.get(display_emotion)

    if (
        emoji_path
        and os.path.exists(emoji_path)
        and len(faces) > 0
    ):

        emoji = cv2.imread(
            emoji_path,
            cv2.IMREAD_UNCHANGED
        )

        x, y, w, h = faces[0]

        # Emoji covers face
        emoji_size = int(max(w, h) * 1.5)

        emoji = cv2.resize(
            emoji,
            (emoji_size, emoji_size)
        )

        emoji_x = x + w // 2 - emoji_size // 2
        emoji_y = y + h // 2 - emoji_size // 2

        frame = overlay_png(
            frame,
            emoji,
            emoji_x,
            emoji_y
        )

    # Confidence Score
    confidence_text = f"Confidence: {display_confidence:.1f}%"

    cv2.putText(
        frame,
        confidence_text,
        (20, frame.shape[0] - 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 0),
        4,
        cv2.LINE_AA
    )

    cv2.putText(
        frame,
        confidence_text,
        (20, frame.shape[0] - 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 100, 0),
        2,
        cv2.LINE_AA
    )

    # Emotion History
    history_text = " -> ".join(emotion_timeline)

    cv2.putText(
        frame,
        history_text,
        (20, frame.shape[0] - 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 0, 0),
        4,
        cv2.LINE_AA
    )

    cv2.putText(
        frame,
        history_text,
        (20, frame.shape[0] - 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 140, 0),
        2,
        cv2.LINE_AA
    )

    cv2.imshow(
        "Emotion Detector",
        frame
    )

    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):
        break

print("\n")
print("=" * 45)
print("         MOOD ANALYTICS DASHBOARD")
print("=" * 45)

total = sum(emotion_counts.values())

if total > 0:

    for emotion, count in sorted(
        emotion_counts.items(),
        key=lambda x: x[1],
        reverse=True
    ):

        percentage = (count / total) * 100

        if percentage > 0:
            print(
                f"{emotion.capitalize():<10}: "
                f"{percentage:.1f}%"
            )

    dominant_mood = max(
        emotion_counts,
        key=emotion_counts.get
    )

    print("\nDominant Mood:", dominant_mood.capitalize())

print("=" * 45)
cap.release()
cv2.destroyAllWindows()


# ==============================
# MOOD ANALYTICS DASHBOARD
# ==============================

total = sum(emotion_counts.values())

if total > 0:

    dashboard = 255 * np.ones((500, 800, 3), dtype=np.uint8)

    cv2.putText(
        dashboard,
        "Mood Analytics Dashboard",
        (80, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.0,
        (0, 0, 0),
        2
    )

    emotions_sorted = sorted(
        emotion_counts.items(),
        key=lambda x: x[1],
        reverse=True
    )

    y = 120

    for emotion, count in emotions_sorted:

        percentage = (count / total) * 100

        if percentage < 0.1:
            continue

        cv2.putText(
            dashboard,
            f"{emotion.capitalize()}",
            (50, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 0, 0),
            2
        )

        bar_length = int(percentage * 5)

        cv2.rectangle(
            dashboard,
            (180, y - 20),
            (180 + bar_length, y + 10),
            (0, 200, 0),
            -1
        )

        cv2.rectangle(
            dashboard,
            (180, y - 20),
            (680, y + 10),
            (0, 0, 0),
            2
        )

        cv2.putText(
            dashboard,
            f"{percentage:.1f}%",
            (700, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 0, 0),
            2
        )

        y += 60

    dominant_mood = max(
        emotion_counts,
        key=emotion_counts.get
    )

    cv2.putText(
        dashboard,
        f"Dominant Mood: {dominant_mood.capitalize()}",
        (50, 430),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        (255, 0, 0),
        2
    )

    while True:

        cv2.imshow(
            "Mood Analytics Dashboard",
            dashboard
        )

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):
            break

    cv2.destroyAllWindows()