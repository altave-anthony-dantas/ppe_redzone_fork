# sauron_forklift_ppe_redzone/utils/detection_utils.py

import math
from typing import List, Tuple


def calculate_iou(boxA: List[int], boxB: List[int]) -> float:
    """
    Calculates the Intersection over Union (IoU) of two bounding boxes.

    Args:
        boxA (List[int]): First bounding box in [x1, y1, x2, y2] format.
        boxB (List[int]): Second bounding box in [x1, y1, x2, y2] format.

    Returns:
        float: The IoU value, between 0.0 and 1.0.
    """
    xA = max(boxA[0], boxB[0])
    yA = max(boxA[1], boxB[1])
    xB = min(boxA[2], boxB[2])
    yB = min(boxA[3], boxB[3])

    inter_area = max(0, xB - xA) * max(0, yB - yA)

    boxA_area = (boxA[2] - boxA[0]) * (boxA[3] - boxA[1])
    boxB_area = (boxB[2] - boxB[0]) * (boxB[3] - boxB[1])

    union_area = float(boxA_area + boxB_area - inter_area)

    iou = inter_area / union_area if union_area > 0 else 0.0

    return iou