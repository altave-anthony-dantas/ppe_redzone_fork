# sauron_forklift_ppe_redzone/forklift_ppe_redzone_filter.py

from typing import List
from decouple import config
from sauron_base.frame import Frame
from sauron_base.filter import Filter
from sauron_base.person import Person
from sauron_forklift_detection.schemas.forklift import Forklift
from shapely.geometry import Point as ShapelyPoint, Polygon as ShapelyPolygon

# Nossos módulos locais
from .models import RedZone
from .dynamic_redzone.dynamic_redzone_config import DynamicRedzonesConfig
from .dynamic_redzone.dynamic_redzone_manager import DynamicRedzonesManager
from .utils.detection_utils import calculate_iou 
from .utils.redzone_alerts_logger import RedZoneAlertsLogger

class ForkLiftPpeRedzone(Filter):
    def __init__(self, device: str) -> None:
        super().__init__()
        self.device = device
        
        self.FORKLIFT_EXTENSION_NAME = config("FORKLIFT_DETECTION_EXTENSION", default="forklifts", cast=str)
        self.REQUIRED_PPES = config("FORKLIFT_REDZONE_REQUIRED_PPES", default="safety_helmet,safety_vest", cast=lambda x: [item.strip() for item in x.split(',')])
        self.OPERATOR_IOU_THRESHOLD = config("OPERATOR_IOU_THRESHOLD", default=0.4, cast=float)
        
        self.drz_config = DynamicRedzonesConfig()
        self.drz_manager = DynamicRedzonesManager(self.drz_config)

        self.alert_logger = RedZoneAlertsLogger(...) # Seu logger aqui

    def _person_has_required_ppes(self, person: Person) -> bool:
        for ppe_name in self.REQUIRED_PPES:
            ppe_object = person.ppes.get(ppe_name)
            if not ppe_object or not ppe_object.is_present:
                return False
        return True

    def apply(self, frame: Frame) -> Frame:
        frame.redzones = []
        frame.extensions["forklift_redzone_alerts"] = []

        forklifts: List[Forklift] = frame.extensions.get(self.FORKLIFT_EXTENSION_NAME, [])
        people: List[Person] = frame.people

        for forklift_obj in forklifts:
            redzone_obj = self.drz_manager.create_dynamic_redzone(forklift_obj, frame.raw_image)

            if redzone_obj:
                frame.redzones.append(redzone_obj)
                
                if len(redzone_obj.coordinates) < 3: continue
                
                redzone_polygon = ShapelyPolygon(redzone_obj.coordinates)

                for person_obj in people:
                    person_center = person_obj.center
                    
                    if redzone_polygon.contains(ShapelyPoint(person_center)):
                        
                        operator_iou = calculate_iou(person_obj.bbox, forklift_obj.bbox)
                        
                        if operator_iou < self.OPERATOR_IOU_THRESHOLD:
                            if not self._person_has_required_ppes(person_obj):
                                missing_ppes = [ppe for ppe in self.REQUIRED_PPES if not person_obj.ppes.get(ppe) or not person_obj.ppes.get(ppe).is_present]
                                alert_data = {"alert_type": "PPE_VIOLATION_REDZONE", "forklift_id": forklift_obj.id, "invader_id": person_obj.id, "invader_bbox": str(person_obj.bbox), "missing_ppes": ",".join(missing_ppes)}
                                self.alert_logger.log_alert(alert_data)
                                frame.extensions["forklift_redzone_alerts"].append(alert_data)
        return frame