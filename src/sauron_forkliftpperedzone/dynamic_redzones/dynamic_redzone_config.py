from typing import List

from decouple import Csv, config


class DynamicRedzonesConfig:
    """Initialize dynamic redzone configuration with environment variables."""

    def __init__(self) -> None:
        """Dynamic Redzones Config initialization."""
        self.foot_confidence: float = config(
            "DYNAMIC_REDZONE_FOOT_CONFIDENCE", cast=float, default=0.3
        )
        self.ellipse_x_axis_length: float = config(
            "DYNAMIC_REDZONE_ELLIPSE_X_AXIS_LENGTH", cast=float, default=1.0
        )
        self.ellipse_y_axis_length: float = config(
            "DYNAMIC_REDZONE_ELLIPSE_Y_AXIS_LENGTH", cast=float, default=0.35
        )
        self.ellipse_section_angle_extent: int = config(
            "DYNAMIC_REDZONE_ELLIPSE_SECTION_ANGLE_EXTENT", cast=int, default=30
        )
        self.enable_trajectory_estimation: bool = config(
            "DYNAMIC_REDZONE_ENABLE_TRAJECTORY_ESTIMATION", cast=bool, default=False
        )
        self.movement_threshold: float = config(
            "DYNAMIC_REDZONE_MOVEMENT_THRESHOLD", cast=float, default=0.2
        )
        self.target_moving_objects: List[str] = config(
            "DYNAMIC_REDZONE_TARGET_MOVING_OBJECTS", cast=Csv(str), default="machines,"
        )
        self.enable_dynamic_redzone_only_with_movement: List[bool] = config(
            "DYNAMIC_REDZONE_ENABLE_ONLY_WITH_MOVEMENT", cast=Csv(bool), default="'',"
        )
        self.machine_movement_tolerance_frames: int = config(
            "DYNAMIC_REDZONE_MACHINE_MOVEMENT_TOLERANCE_FRAMES", cast=int, default=120
        )
        self.centroid_history_size: int = config(
            "DYNAMIC_REDZONE_CENTROID_HISTORY_SIZE", cast=int, default=15
        )
        self.ellipse_num_points: int = config(
            "DYNAMIC_REDZONE_ELLIPSE_NUM_POINTS", cast=int, default=180
        )
        self.flow_threshold: float = config("DYNAMIC_REDZONE_FLOW_THRESHOLD", cast=float, default=1)
        self.flow_increase_factor: float = config(
            "DYNAMIC_REDZONE_FLOW_INCREASE_FACTOR", cast=float, default=1
        )
        self.ellipse_section_num_points: int = config(
            "DYNAMIC_REDZONE_ELLIPSE_SECTION_NUM_POINTS", cast=int, default=100
        )
        self.motion_noise_threshold: float = config(
            "DYNAMIC_REDZONE_MOTION_NOISE_THRESHOLD", cast=float, default=1.0
        )
        self.motion_object_size_noise_threshold_percentage: float = config(
            "DYNAMIC_REDZONE_MOTION_OBJECT_SIZE_NOISE_THRESHOLD_PERCENTAGE", cast=float, default=0.5
        )