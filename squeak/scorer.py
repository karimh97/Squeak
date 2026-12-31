"""Core scoring engine: holds per-object timers, event log, pause/resume state."""

import time
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class ObjectConfig:
    name: str
    hotkey: str


@dataclass
class ScoringEvent:
    object_name: str
    event_type: str  # 'start' or 'stop'
    t: float         # seconds from trial start (excluding paused time)


@dataclass
class ObjectStats:
    name: str
    total_time: float
    bouts: int
    mean_bout: float


class Scorer:
    """Toggle-style scorer: a hotkey press starts an exploration bout, the
    next press ends it. Trial time excludes any time the trial was paused."""

    def __init__(self, objects: list[ObjectConfig], duration: Optional[float] = None,
                 threshold: Optional[float] = None, rule: str = "combined"):
        if rule not in ("combined", "any", "all") or (threshold is not None and threshold <= 0):
            raise ValueError("Invalid exploration cutoff")
        self.threshold = threshold
        self.rule = rule
        self.deadline = duration
        self.reason = "timer"
        self.objects = objects
        self.duration = duration  # seconds, or None for open-ended

        self.events: list[ScoringEvent] = []
        self._active_starts: dict[str, float] = {}        # object -> start t
        self._accum: dict[str, float] = {o.name: 0.0 for o in objects}
        self._bouts: dict[str, int] = {o.name: 0 for o in objects}

        self._t0: Optional[float] = None    # wall clock at trial start
        self._stopped: bool = False
        self._elapsed_at_stop: Optional[float] = None
        self._paused: bool = False
        self._pause_started_wall: Optional[float] = None
        self._paused_total: float = 0.0

    # --- lifecycle -----------------------------------------------------

    def start(self) -> None:
        if self._t0 is None:
            self._t0 = time.monotonic()

    def pause(self) -> None:
        if self._paused or self._stopped or self._t0 is None:
            return
        t = self.now()
        # Close any in-progress bouts at the moment of pause
        for name in list(self._active_starts.keys()):
            self._close_bout(name, t)
        self._paused = True
        if self.deadline is None or t < self.deadline:
            self._schedule(t)
        self._pause_started_wall = self._t0 + self._paused_total + t

    def resume(self) -> None:
        if not self._paused or self._stopped:
            return
        self._paused_total += time.monotonic() - self._pause_started_wall
        self._paused = False
        self._pause_started_wall = None

    def stop(self) -> None:
        if self._stopped:
            return
        t = self.now()
        for name in list(self._active_starts.keys()):
            self._close_bout(name, t)
        self._stopped = True
        self._elapsed_at_stop = t

    # --- scoring -------------------------------------------------------

    def toggle(self, object_name: str) -> bool:
        """Press the object's hotkey. Returns True if now actively scoring."""
        if self._t0 is None or self._paused or self._stopped:
            return object_name in self._active_starts
        if object_name not in self._accum:
            return False  # unknown object
        t = self.now()
        if self.deadline is not None and t >= self.deadline:
            return self.is_active(object_name)
        if object_name in self._active_starts:
            self._close_bout(object_name, t)
            self._schedule(t)
            return False
        self._active_starts[object_name] = t
        self._bouts[object_name] += 1
        self.events.append(ScoringEvent(object_name, 'start', t))
        self._schedule(t)
        return True

    def _schedule(self, t: float) -> None:
        # Between key events each active track gains one second per second.
        # Compute the exact crossing now, independent of the GUI refresh rate.
        self.deadline, self.reason = self.duration, "timer"
        if not self.threshold or not self._active_starts:
            return
        remaining = {name: self.threshold - self._time_at(name, t) for name in self._accum}
        active = self._active_starts
        if self.rule == "combined":
            delay = (self.threshold - sum(self._time_at(n, t) for n in remaining)) / len(active)
        elif self.rule == "any":
            delay = min(remaining[n] for n in active)
        else:
            if any(left > 1e-9 and name not in active for name, left in remaining.items()):
                return
            delay = max(remaining.values())
        crossing = t + max(0, delay)
        if self.duration is None or crossing < self.duration:
            self.deadline, self.reason = crossing, "exploration_limit"

    def progress(self) -> float:
        totals = [self.time_for(n) for n in self._accum]
        return {"combined": sum, "any": max, "all": min}[self.rule](totals)

    def _close_bout(self, name: str, t: float) -> None:
        start = self._active_starts.pop(name, None)
        if start is None:
            return
        self._accum[name] += max(0.0, t - start)
        self.events.append(ScoringEvent(name, 'stop', t))

    # --- queries -------------------------------------------------------

    def now(self) -> float:
        if self._elapsed_at_stop is not None:
            return self._elapsed_at_stop
        if self._t0 is None:
            return 0.0
        if self._paused and self._pause_started_wall is not None:
            return self._pause_started_wall - self._t0 - self._paused_total
        elapsed = time.monotonic() - self._t0 - self._paused_total
        return min(elapsed, self.deadline) if self.deadline is not None else elapsed

    def time_for(self, name: str) -> float:
        return self._time_at(name, self.now())

    def _time_at(self, name: str, t: float) -> float:
        base = self._accum.get(name, 0.0)
        if name in self._active_starts:
            base += max(0.0, t - self._active_starts[name])
        return base

    def bouts_for(self, name: str) -> int:
        return self._bouts.get(name, 0)

    def is_active(self, name: str) -> bool:
        return name in self._active_starts

    def is_paused(self) -> bool:
        return self._paused

    def is_stopped(self) -> bool:
        return self._stopped

    def is_started(self) -> bool:
        return self._t0 is not None

    def is_complete(self) -> bool:
        return self.deadline is not None and self.now() >= self.deadline

    def stats(self) -> list[ObjectStats]:
        out = []
        for o in self.objects:
            n = o.name
            t = self.time_for(n)
            b = self.bouts_for(n)
            out.append(ObjectStats(n, t, b, (t / b) if b else 0.0))
        return out
