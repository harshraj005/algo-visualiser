"""Pure page replacement algorithms (FIFO, LRU) returning step-by-step snapshots."""

from collections import deque
from typing import Any


def _make_step(
    page: int | None,
    frames: list[int],
    hit: bool,
    hits: int,
    faults: int,
    replaced: int | None = None,
    message: str = "",
) -> dict[str, Any]:
    """Build a page replacement step dict with a fresh copy of frames."""
    return {
        "page": page,
        "frames": list(frames),
        "hit": hit,
        "hits": hits,
        "faults": faults,
        "replaced": replaced,
        "message": message,
    }


def fifo_page_replacement(pages: list[int], capacity: int) -> list[dict[str, Any]]:
    """Return step-by-step snapshots of FIFO page replacement."""
    if capacity < 1:
        raise ValueError("Frame capacity must be at least 1.")
    if not pages:
        return [_make_step(None, [], False, 0, 0, message="Page reference string is empty.")]

    frames: list[int] = []
    order: deque[int] = deque()
    hits = 0
    faults = 0
    steps: list[dict[str, Any]] = []

    for page in pages:
        if page in frames:
            hits += 1
            steps.append(
                _make_step(
                    page,
                    frames,
                    True,
                    hits,
                    faults,
                    message=f"Page {page}: HIT (frames: {frames}).",
                )
            )
        else:
            faults += 1
            replaced = None
            if len(frames) < capacity:
                frames.append(page)
                order.append(page)
                msg = f"Page {page}: FAULT, loaded into free frame."
            else:
                replaced = order.popleft()
                idx = frames.index(replaced)
                frames[idx] = page
                order.append(page)
                msg = f"Page {page}: FAULT, replaced {replaced} (oldest)."
            steps.append(_make_step(page, frames, False, hits, faults, replaced=replaced, message=msg))

    return steps


def lru_page_replacement(pages: list[int], capacity: int) -> list[dict[str, Any]]:
    """Return step-by-step snapshots of LRU page replacement."""
    if capacity < 1:
        raise ValueError("Frame capacity must be at least 1.")
    if not pages:
        return [_make_step(None, [], False, 0, 0, message="Page reference string is empty.")]

    frames: list[int] = []
    last_used: dict[int, int] = {}
    hits = 0
    faults = 0
    steps: list[dict[str, Any]] = []

    for time_idx, page in enumerate(pages):
        if page in frames:
            hits += 1
            last_used[page] = time_idx
            steps.append(
                _make_step(
                    page,
                    frames,
                    True,
                    hits,
                    faults,
                    message=f"Page {page}: HIT (frames: {frames}).",
                )
            )
        else:
            faults += 1
            replaced = None
            if len(frames) < capacity:
                frames.append(page)
                msg = f"Page {page}: FAULT, loaded into free frame."
            else:
                replaced = min(frames, key=lambda p: last_used[p])
                idx = frames.index(replaced)
                frames[idx] = page
                del last_used[replaced]
                msg = f"Page {page}: FAULT, replaced {replaced} (least recently used)."
            last_used[page] = time_idx
            steps.append(_make_step(page, frames, False, hits, faults, replaced=replaced, message=msg))

    return steps
