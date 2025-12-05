import math
import uuid
from typing import List, Tuple
from sauron_base.redzone import Redzone

class Point(tuple):
    def __new__(cls, x, y):
        return tuple.__new__(cls, (x, y))
    @property
    def x(self):
        return self[0]
    @property
    def y(self):
        return self[1]

class ObjectDynamicRedzones:
    def __init__(self, ellipse_num_points: int, ellipse_x_axis_length: float, ellipse_y_axis_length: float):
        self.ellipse_num_points = ellipse_num_points
        self.ellipse_x_axis_length = ellipse_x_axis_length
        self.ellipse_y_axis_length = ellipse_y_axis_length

    def _calculate_ellipse_properties(self, bbox: list[float]) -> tuple[Point, Point]:
        x1, y1, x2, y2 = bbox
        bbox_height = abs(y2 - y1)
        center = Point(int((x1 + x2) / 2), int(y2))
        axes_length = Point(
            int(self.ellipse_x_axis_length * bbox_height),
            int(self.ellipse_y_axis_length * bbox_height),
        )
        return center, axes_length

    def _create_ellipse_points(self, center: Point, axes_length: Point) -> List[Tuple[int, int]]:
        points = []
        for i in range(self.ellipse_num_points):
            angle = 2 * math.pi * i / self.ellipse_num_points
            x = int(center.x + axes_length.x * math.cos(angle))
            y = int(center.y + axes_length.y * math.sin(angle))
            points.append((x, y))
        return points

    def create_dynamic_redzone(self, object_id: int, bbox: list[float]) -> Redzone:
        center, axes_length = self._calculate_ellipse_properties(bbox)
        coordinates = self._create_ellipse_points(center, axes_length)
        return Redzone(id=str(uuid.uuid4()), name=f"Dynamic Redzone {object_id}", coordinates=coordinates, limit=0)