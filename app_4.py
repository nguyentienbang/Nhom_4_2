from modules.ui_dashboard import (
    draw_dashboard
)




draw_dashboard(
    frame,
    speed=speed_kmh,
    speed_limit=shared.speed_limit,
    fcw_status=fcw_status,
    lane_status=lane_status,
    sign=sign,
    fps=fps
)





warning_text = ""

if fcw_status == "DANGER":

    warning_text = "COLLISION WARNING"

elif lane_status != "CENTER":

    warning_text = "LANE DEPARTURE"

elif overspeed_status == "OVERSPEED":

    warning_text = "SLOW DOWN"








if warning_text != "":

    cv2.rectangle(
        frame,
        (100,120),
        (420,180),
        (0,0,255),
        -1
    )

    cv2.putText(
        frame,
        warning_text,
        (110,160),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255,255,255),
        2
    )