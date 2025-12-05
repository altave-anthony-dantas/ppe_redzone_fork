import pytest
from unittest.mock import MagicMock, PropertyMock

from sauron_base.frame import Frame
from sauron_base.person import Person
from sauron_forklift_detection.schemas.forklift import Forklift

from sauron_forklift_ppe_redzone.forklift_ppe_redzone_filter import ForkliftPPERedZoneFilter

@pytest.fixture
def filter_instance():
    """Retorna uma instância do ForkliftPPERedZoneFilter."""
    return ForkliftPPERedZoneFilter(device="cpu")

@pytest.fixture
def base_frame():
    """Retorna um objeto Frame básico para os testes."""
    frame = Frame(
        camera_id="test_cam",
        timestamp_ms=1000,
        camera_timestamp_ms=1000,
        sequence_number=1,
        raw_image=MagicMock()
    )
    frame.extensions["forklifts"] = []
    frame.people = []
    return frame

@pytest.fixture
def moving_forklift():
    """Cria um mock de uma empilhadeira em movimento."""
    forklift = MagicMock(spec=Forklift)
    forklift.id = 1
    forklift.bbox = [100, 100, 200, 200]
    forklift.is_moving.return_value = True
    return forklift

# Fixture para simular uma empilhadeira parada
@pytest.fixture
def stationary_forklift():
    """Cria um mock de uma empilhadeira parada."""
    forklift = MagicMock(spec=Forklift)
    forklift.id = 1
    forklift.bbox = [100, 100, 200, 200]
    # Simulamos que o método is_moving() sempre retorna False
    forklift.is_moving.return_value = False
    return forklift

# Fixture para simular uma pessoa COM os EPIs necessários
@pytest.fixture
def person_with_ppe():
    """Cria um mock de uma pessoa com EPIs."""
    person = MagicMock(spec=Person)
    person.id = 101
    person.bbox = [150, 150, 180, 190] # Posição que pode invadir a zona
    
    # Propriedade .center para a checagem de invasão
    type(person).center = PropertyMock(return_value=(165, 170))
    
    # Simula o dicionário 'ppes' com o resultado do filtro PPE
    ppe_helmet = MagicMock()
    ppe_helmet.is_present = True
    ppe_vest = MagicMock()
    ppe_vest.is_present = True
    
    person.ppes = {
        "safety_helmet": ppe_helmet,
        "safety_vest": ppe_vest
    }
    return person

# Fixture para simular uma pessoa SEM um EPI
@pytest.fixture
def person_without_ppe():
    """Cria um mock de uma pessoa sem EPIs."""
    person = MagicMock(spec=Person)
    person.id = 102
    person.bbox = [150, 150, 180, 190] # Posição que pode invadir a zona
    type(person).center = PropertyMock(return_value=(165, 170))
    
    # Simula o dicionário 'ppes' com um EPI faltando
    ppe_helmet = MagicMock()
    ppe_helmet.is_present = True
    ppe_vest = MagicMock()
    ppe_vest.is_present = False # Colete ausente!
    
    person.ppes = {
        "safety_helmet": ppe_helmet,
        "safety_vest": ppe_vest
    }
    return person