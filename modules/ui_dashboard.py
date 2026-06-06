import cv2

def draw_dashboard(
    frame,
    speed,
    speed_limit,
    fcw_status,
    lane_status,
    sign,
    fps
):

    h, w = frame.shape[:2]

    bar_h = 60

    cv2.rectangle(
        frame,
        (0, h-bar_h),
        (w, h),
        (40,40,40),
        -1
    )

    cv2.putText(
        frame,
        "Alert: ON",
        (10, h-20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255,255,255),
        2
    )

    cv2.putText(
        frame,
        f"Speed: {speed:.1f} km/h",
        (140, h-20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255,255,255),
        2
    )

    cv2.putText(
        frame,
        f"Limit:{speed_limit}",
        (340, h-20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0,255,255),
        2
    )

    cv2.putText(
        frame,
        f"FPS:{fps:.1f}",
        (500, h-20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0,255,0),
        2
    )

    # traffic sign
    cv2.rectangle(
        frame,
        (10,10),
        (90,90),
        (255,255,255),
        -1
    )

    cv2.putText(
        frame,
        sign,
        (20,60),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,0,255),
        3
    )

    return frame