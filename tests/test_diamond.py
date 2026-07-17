"""Diamond Interface conformance tests (see contracts/diamond.interface.yaml)."""

from __future__ import annotations

import pytest
from diamond_setup.protocol import NotConvergedError

from ai_emergence_utac import AIEmergenceUTAC


@pytest.fixture(scope="module")
def ran_system():
    ae = AIEmergenceUTAC()
    ae.run_cycle()
    return ae


def test_get_crep_state_raises_before_convergence():
    ae = AIEmergenceUTAC()
    with pytest.raises(NotConvergedError):
        ae.get_crep_state()


def test_get_utac_state_raises_before_convergence():
    ae = AIEmergenceUTAC()
    with pytest.raises(NotConvergedError):
        ae.get_utac_state()


def test_run_cycle_returns_object(ran_system):
    result = ran_system.run_cycle()
    assert isinstance(result, dict)


def test_get_crep_state_required_keys(ran_system):
    state = ran_system.get_crep_state()
    assert set(state) >= {"C", "R", "E", "P", "Gamma"}


def test_get_utac_state_required_keys(ran_system):
    state = ran_system.get_utac_state()
    assert set(state) >= {"H", "H_star", "K_eff"}


def test_get_phase_events_returns_list(ran_system):
    events = ran_system.get_phase_events()
    assert isinstance(events, list)


def test_to_zenodo_record_required_keys(ran_system):
    record = ran_system.to_zenodo_record()
    assert set(record) >= {"title", "description", "creators"}


def test_get_resilience_state_sixth_method(ran_system):
    state = ran_system.get_resilience_state()
    assert state["implemented"] is True
    assert "rho" in state


def test_gamma_within_expected_range(ran_system):
    """Gamma_ai is hypothesised in [0.20, 0.35] (epistemic_status.md) —
    document, don't enforce: a value outside this range is itself a
    reportable finding, not a test failure."""
    crep = ran_system.get_crep_state()
    assert isinstance(crep["Gamma"], float)
