# Importa as fixtures que criamos em conftest.py
from tests.conftest import (
    filter_instance,
    base_frame,
    moving_forklift,
    stationary_forklift,
    person_with_ppe,
    person_without_ppe,
)

def test_apply_stationary_forklift_no_alert(filter_instance, base_frame, stationary_forklift, person_without_ppe):
    """
    Cenário: Empilhadeira PARADA.
    Verifica se NENHUM alerta é gerado, mesmo com uma pessoa sem EPI perto.
    """
    # Arrange: Prepara o frame com os objetos do cenário
    base_frame.extensions["forklifts"].append(stationary_forklift)
    base_frame.people.append(person_without_ppe)

    # Act: Executa o método a ser testado
    result_frame = filter_instance.apply(base_frame)

    # Assert: Verifica se o resultado é o esperado
    assert len(result_frame.redzones) == 0 # Nenhuma redzone deve ser criada
    assert len(result_frame.extensions["forklift_redzone_alerts"]) == 0

def test_apply_person_with_ppe_no_alert(filter_instance, base_frame, moving_forklift, person_with_ppe):
    """
    Cenário: Invasor COM EPI.
    Verifica se NENHUM alerta é gerado quando a pessoa tem os EPIs corretos.
    """
    # Arrange
    base_frame.extensions["forklifts"].append(moving_forklift)
    base_frame.people.append(person_with_ppe)

    # Act
    result_frame = filter_instance.apply(base_frame)

    # Assert
    assert len(result_frame.redzones) > 0 # A redzone deve ser criada
    assert len(result_frame.extensions["forklift_redzone_alerts"]) == 0

def test_apply_invader_without_ppe_generates_alert(filter_instance, base_frame, moving_forklift, person_without_ppe):
    """
    Cenário: Invasor SEM EPI.
    Verifica se UM alerta é gerado quando o invasor não tem os EPIs.
    """
    # Arrange
    base_frame.extensions["forklifts"].append(moving_forklift)
    base_frame.people.append(person_without_ppe)

    # Act
    result_frame = filter_instance.apply(base_frame)

    # Assert
    alerts = result_frame.extensions["forklift_redzone_alerts"]
    assert len(result_frame.redzones) > 0
    assert len(alerts) == 1 # Exatamente um alerta deve ser gerado
    assert alerts[0]["alert_type"] == "PPE_VIOLATION_REDZONE"
    assert alerts[0]["invader_id"] == person_without_ppe.id
    assert "safety_vest" in alerts[0]["missing_ppes"]

def test_apply_operator_without_ppe_no_alert(filter_instance, base_frame, moving_forklift, person_without_ppe):
    """
    Cenário: OPERADOR sem EPI.
    Verifica se NENHUM alerta é gerado, pois o operador deve ser excluído.
    """
    # Arrange: Posicionamos a pessoa para ter alta sobreposição com a empilhadeira (ser o operador)
    person_without_ppe.bbox = [110, 110, 190, 190] 
    
    base_frame.extensions["forklifts"].append(moving_forklift)
    base_frame.people.append(person_without_ppe)

    # Act
    result_frame = filter_instance.apply(base_frame)

    # Assert
    assert len(result_frame.redzones) > 0
    assert len(result_frame.extensions["forklift_redzone_alerts"]) == 0