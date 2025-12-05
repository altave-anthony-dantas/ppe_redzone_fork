from typing import Optional
import numpy as np
from sauron_base.redzone import Redzone
from sauron_forklift_detection.schemas.forklift import Forklift

from .dynamic_redzone_config import DynamicRedzonesConfig
from .object_dynamic_redzone import ObjectDynamicRedzones

class DynamicRedzonesManager:
    def __init__(self, config: "DynamicRedzonesConfig") -> None:
        self.config = config
        self.object_dynamic_redzone = ObjectDynamicRedzones(
            self.config.ellipse_num_points,
            self.config.ellipse_x_axis_length,
            self.config.ellipse_y_axis_length,
        )

    def create_dynamic_redzone(self, moving_object: Forklift, image: np.ndarray) -> Optional[Redzone]:
        is_moving = moving_object.is_moving(image, self.config.movement_threshold)
        
        if not is_moving:
            return None

        x1, y1, x2, y2 = moving_object.bbox

        return self.object_dynamic_redzone.create_dynamic_redzone(
            moving_object.id, [x1, y1, x2, y2]
        )