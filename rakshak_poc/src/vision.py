import cv2
from ultralytics import YOLO


# Classes we want to identify
ROAD_USER_CLASSES = {
    0: "person",
    1: "bicycle",
    2: "car",
    3: "motorcycle",
    5: "bus",
    7: "truck"
}


def analyze_video(
    video_path,
    confidence=0.35,
    sample_every=15,
    max_frames=30
):
    """
    Analyze selected video frames using pretrained YOLO.

    Note:
    This detects objects, NOT accidents.
    """

    # Load pretrained YOLO model
    model = YOLO("yolov8n.pt")

    # Open video
    cap = cv2.VideoCapture(str(video_path))

    if not cap.isOpened():
        raise ValueError("Could not open video.")

    detections = []
    preview = None

    frame_index = 0
    analyzed_frames = 0

    try:
        while analyzed_frames < max_frames:

            success, frame = cap.read()

            if not success:
                break

            # Process only selected frames
            if frame_index % sample_every == 0:

                results = model.predict(
                    frame,
                    conf=confidence,
                    verbose=False
                )

                result = results[0]

                # Draw detection boxes
                annotated_frame = result.plot()

                if preview is None:
                    preview = cv2.cvtColor(
                        annotated_frame,
                        cv2.COLOR_BGR2RGB
                    )

                # Extract detection information
                if result.boxes is not None:

                    for box in result.boxes:

                        class_id = int(box.cls.item())

                        if class_id in ROAD_USER_CLASSES:

                            coordinates = box.xyxy[0].tolist()

                            detections.append({
                                "frame_number": frame_index,
                                "object": ROAD_USER_CLASSES[class_id],
                                "confidence": round(
                                    float(box.conf.item()), 3
                                ),
                                "x1": round(coordinates[0], 1),
                                "y1": round(coordinates[1], 1),
                                "x2": round(coordinates[2], 1),
                                "y2": round(coordinates[3], 1)
                            })

                analyzed_frames += 1

            frame_index += 1

    finally:
        cap.release()

    if analyzed_frames == 0:
        raise ValueError("No readable video frames found.")

    return {
        "detections": detections,
        "frames_analyzed": analyzed_frames,
        "preview": preview
    }
