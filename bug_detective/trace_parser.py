"""Parse Python tracebacks into structured data."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

FRAME_RE = re.compile(r'^\s*File "(?P<file>.+?)", line (?P<line>\d+), in (?P<func>.+?)\s*$')
EXC_RE = re.compile(r"^(?P<type>[A-Za-z_][\w.]*(?:Error|Exception|Exit|Interrupt|Warning)?)\s*(?::\s*(?P<msg>.*))?$")


@dataclass
class Frame:
    file: str
    line: int
    function: str
    code: str = ""


@dataclass
class ParsedTrace:
    frames: list[Frame] = field(default_factory=list)
    exception_type: str = ""
    message: str = ""

    @property
    def crash_frame(self) -> Frame | None:
        """The innermost frame, where the program actually crashed."""
        return self.frames[-1] if self.frames else None

    def files(self) -> list[str]:
        """Unique file names in the order they appear in the trace."""
        seen: list[str] = []
        for frame in self.frames:
            if frame.file not in seen:
                seen.append(frame.file)
        return seen


def parse_traceback(text: str) -> ParsedTrace:
    """Parse a Python traceback string.

    If the text holds several chained tracebacks, the last one is used
    because it is the final error.
    """
    lines = text.strip().splitlines()

    start = 0
    for i, raw in enumerate(lines):
        if raw.startswith("Traceback (most recent call last)"):
            start = i + 1
    lines = lines[start:]

    trace = ParsedTrace()
    i = 0
    while i < len(lines):
        match = FRAME_RE.match(lines[i])
        if match:
            frame = Frame(
                file=match.group("file"),
                line=int(match.group("line")),
                function=match.group("func"),
            )
            if i + 1 < len(lines):
                nxt = lines[i + 1]
                if nxt[:1].isspace() and not FRAME_RE.match(nxt) and not set(nxt.strip()) <= set("^~"):
                    frame.code = nxt.strip()
                    i += 1
            trace.frames.append(frame)
        i += 1

    for raw in reversed(lines):
        stripped = raw.strip()
        if not stripped or FRAME_RE.match(raw):
            continue
        exc = EXC_RE.match(stripped)
        if exc and ("Error" in stripped or "Exception" in stripped or ":" in stripped):
            trace.exception_type = exc.group("type")
            trace.message = (exc.group("msg") or "").strip()
            break

    return trace