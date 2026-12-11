"""Pure CPU scheduling algorithms returning Gantt charts, metrics, and steps."""

from collections import deque
from typing import Any


def _validate_processes(processes: list[dict[str, Any]]) -> None:
    """Validate process arrival and burst times."""
    for proc in processes:
        if proc["arrival"] < 0 or proc["burst"] <= 0:
            raise ValueError(f"Invalid arrival/burst for {proc['pid']}: arrival >= 0 and burst > 0 required.")


def _build_result(
    gantt: list[tuple[str, int, int]],
    processes: list[dict[str, Any]],
    completion: dict[str, int],
    steps: list[dict[str, Any]],
) -> dict[str, Any]:
    """Compute turnaround time, waiting time, and averages from completion times."""
    table: list[dict[str, Any]] = []
    for proc in processes:
        pid = proc["pid"]
        comp = completion[pid]
        tat = comp - proc["arrival"]
        wt = tat - proc["burst"]
        table.append(
            {
                "pid": pid,
                "arrival": proc["arrival"],
                "burst": proc["burst"],
                "completion": comp,
                "tat": tat,
                "wt": wt,
            }
        )
    n = len(table)
    avg_wt = round(sum(r["wt"] for r in table) / n, 2) if n else 0.0
    avg_tat = round(sum(r["tat"] for r in table) / n, 2) if n else 0.0
    return {
        "gantt": gantt,
        "table": table,
        "avg_wt": avg_wt,
        "avg_tat": avg_tat,
        "steps": steps,
    }


def _non_preemptive(processes: list[dict[str, Any]], key_name: str) -> dict[str, Any]:
    """Run a non-preemptive scheduler selecting ready processes by key_name."""
    if not processes:
        return {"gantt": [], "table": [], "avg_wt": 0.0, "avg_tat": 0.0, "steps": []}
    _validate_processes(processes)

    remaining = sorted(processes, key=lambda p: (p["arrival"], p["pid"]))
    time = 0
    gantt: list[tuple[str, int, int]] = []
    completion: dict[str, int] = {}
    steps: list[dict[str, Any]] = []

    while remaining:
        ready = [p for p in remaining if p["arrival"] <= time]
        if not ready:
            next_arr = remaining[0]["arrival"]
            gantt.append(("IDLE", time, next_arr))
            steps.append(
                {
                    "time": time,
                    "running": "IDLE",
                    "ready_queue": [],
                    "message": f"t={time}: CPU idle until t={next_arr}.",
                }
            )
            time = next_arr
            ready = [p for p in remaining if p["arrival"] <= time]

        if key_name == "fcfs":
            chosen = min(ready, key=lambda p: (p["arrival"], p["pid"]))
        elif key_name == "sjf":
            chosen = min(ready, key=lambda p: (p["burst"], p["arrival"], p["pid"]))
        else:
            chosen = min(ready, key=lambda p: (p.get("priority", 0), p["arrival"], p["pid"]))

        remaining.remove(chosen)
        ready_pids = [p["pid"] for p in ready if p["pid"] != chosen["pid"]]
        start = time
        end = time + chosen["burst"]
        gantt.append((chosen["pid"], start, end))
        completion[chosen["pid"]] = end
        steps.append(
            {
                "time": start,
                "running": chosen["pid"],
                "ready_queue": ready_pids,
                "message": f"t={start}: Run {chosen['pid']} for {chosen['burst']}s (finishes at t={end}).",
            }
        )
        time = end

    return _build_result(gantt, processes, completion, steps)


def fcfs(processes: list[dict[str, Any]]) -> dict[str, Any]:
    """First-Come, First-Served (non-preemptive) CPU scheduling."""
    return _non_preemptive(processes, "fcfs")


def sjf(processes: list[dict[str, Any]]) -> dict[str, Any]:
    """Shortest Job First (non-preemptive) CPU scheduling."""
    return _non_preemptive(processes, "sjf")


def priority_scheduling(processes: list[dict[str, Any]]) -> dict[str, Any]:
    """Priority (non-preemptive, lower number = higher priority) CPU scheduling."""
    return _non_preemptive(processes, "priority")


def round_robin(processes: list[dict[str, Any]], quantum: int) -> dict[str, Any]:
    """Round Robin CPU scheduling with time quantum."""
    if quantum <= 0:
        raise ValueError("Time quantum must be greater than 0.")
    if not processes:
        return {"gantt": [], "table": [], "avg_wt": 0.0, "avg_tat": 0.0, "steps": []}
    _validate_processes(processes)

    ordered = sorted(processes, key=lambda p: (p["arrival"], p["pid"]))
    rem_burst = {p["pid"]: p["burst"] for p in ordered}
    gantt: list[tuple[str, int, int]] = []
    completion: dict[str, int] = {}
    steps: list[dict[str, Any]] = []
    queue: deque[dict[str, Any]] = deque()

    idx = 0
    time = 0
    n = len(ordered)

    while idx < n or queue:
        if not queue:
            if ordered[idx]["arrival"] > time:
                next_arr = ordered[idx]["arrival"]
                gantt.append(("IDLE", time, next_arr))
                steps.append(
                    {
                        "time": time,
                        "running": "IDLE",
                        "ready_queue": [],
                        "message": f"t={time}: CPU idle until t={next_arr}.",
                    }
                )
                time = next_arr
            while idx < n and ordered[idx]["arrival"] <= time:
                queue.append(ordered[idx])
                idx += 1

        proc = queue.popleft()
        pid = proc["pid"]
        run_for = min(quantum, rem_burst[pid])
        start = time
        end = time + run_for
        rem_burst[pid] -= run_for
        gantt.append((pid, start, end))

        # Enqueue processes that arrive during this slice before re-queuing proc.
        while idx < n and ordered[idx]["arrival"] <= end:
            queue.append(ordered[idx])
            idx += 1

        if rem_burst[pid] == 0:
            completion[pid] = end
            msg = f"t={start}: Run {pid} for {run_for}s (completed at t={end})."
        else:
            queue.append(proc)
            msg = f"t={start}: Run {pid} for {run_for}s ({rem_burst[pid]}s remaining)."

        steps.append(
            {
                "time": start,
                "running": pid,
                "ready_queue": [p["pid"] for p in queue],
                "message": msg,
            }
        )
        time = end

    return _build_result(gantt, processes, completion, steps)
