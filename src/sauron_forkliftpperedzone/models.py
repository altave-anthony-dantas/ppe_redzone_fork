# sauron_forklift_ppe_redzone/models.py

from typing import List, Optional
from dataclasses import dataclass

@dataclass
class RedZone:
    """Representa a Zona de Risco calculada dinamicamente."""
    bbox: List[int]
    forklift_id: Optional[int] = None