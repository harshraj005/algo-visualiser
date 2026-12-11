"""Pytest suite for OS CPU scheduling algorithms."""

import pytest

from algorithms.scheduling import fcfs, priority_scheduling, round_robin, sjf


def test_fcfs_hand_calculated() -> None:
    """Verify FCFS Gantt, TAT, WT, and averages against hand-calculated values."""
    procs = [
        {"pid": "P1", "arrival": 0, "burst": 4},
        {"pid": "P2", "arrival": 1, "burst": 3},
        {"pid": "P3", "arrival": 2, "burst": 2},
    ]
    res = fcfs(procs)
    assert res["gantt"] == [("P1", 0, 4), ("P2", 4, 7), ("P3", 7, 9)]
    # TAT: P1=4-0=4, P2=7-1=6, P3=9-2=7 -> avg=5.67
    # WT:  P1=0, P2=3, P3=5 -> avg=2.67
    assert res["avg_tat"] == 5.67
    assert res["avg_wt"] == 2.67


def test_sjf_hand_calculated() -> None:
    """Verify non-preemptive SJF selects shortest available job."""
    procs = [
        {"pid": "P1", "arrival": 0, "burst": 7},
        {"pid": "P2", "arrival": 2, "burst": 4},
        {"pid": "P3", "arrival": 4, "burst": 1},
    ]
    res = sjf(procs)
    # P1 runs 0..7, then P3 (burst 1) runs 7..8, then P2 (burst 4) runs 8..12
    assert res["gantt"] == [("P1", 0, 7), ("P3", 7, 8), ("P2", 8, 12)]
    assert res["avg_wt"] == round((0 + 6 + 3) / 3, 2)


def test_priority_hand_calculated() -> None:
    """Verify non-preemptive Priority (lower number = higher priority)."""
    procs = [
        {"pid": "P1", "arrival": 0, "burst": 5, "priority": 3},
        {"pid": "P2", "arrival": 1, "burst": 3, "priority": 1},
        {"pid": "P3", "arrival": 2, "burst": 2, "priority": 2},
    ]
    res = priority_scheduling(procs)
    assert res["gantt"] == [("P1", 0, 5), ("P2", 5, 8), ("P3", 8, 10)]


def test_round_robin_arrivals_while_running() -> None:
    """Verify Round Robin enqueues new arrivals before re-queuing preempted process."""
    procs = [
        {"pid": "P1", "arrival": 0, "burst": 5},
        {"pid": "P2", "arrival": 1, "burst": 3},
        {"pid": "P3", "arrival": 2, "burst": 2},
    ]
    res = round_robin(procs, quantum=2)
    # t=0..2: P1 (rem 3), P2 & P3 arrive -> queue [P2, P3, P1]
    # t=2..4: P2 (rem 1) -> queue [P3, P1, P2]
    # t=4..6: P3 (done) -> queue [P1, P2]
    # t=6..8: P1 (rem 1) -> queue [P2, P1]
    # t=8..9: P2 (done), t=9..10: P1 (done)
    assert res["gantt"] == [
        ("P1", 0, 2),
        ("P2", 2, 4),
        ("P3", 4, 6),
        ("P1", 6, 8),
        ("P2", 8, 9),
        ("P1", 9, 10),
    ]


def test_idle_cpu_gap() -> None:
    """Verify IDLE segment is inserted when CPU has no ready processes."""
    procs = [
        {"pid": "P1", "arrival": 0, "burst": 2},
        {"pid": "P2", "arrival": 5, "burst": 3},
    ]
    res = fcfs(procs)
    assert res["gantt"] == [("P1", 0, 2), ("IDLE", 2, 5), ("P2", 5, 8)]


def test_empty_and_invalid_inputs() -> None:
    """Verify empty process list and invalid quantum/burst."""
    assert fcfs([])["gantt"] == []
    with pytest.raises(ValueError):
        round_robin([{"pid": "P1", "arrival": 0, "burst": 2}], quantum=0)
    with pytest.raises(ValueError):
        fcfs([{"pid": "P1", "arrival": 0, "burst": 0}])
