"""Core data models for the layout system."""

from dataclasses import dataclass, field
from typing import Dict, List, Tuple


@dataclass
class RoomRequirement:
    """Input requirement for a single room."""

    name: str
    min_area: float
    max_area: float


@dataclass
class ProjectInput:
    """Standardized input for the system."""

    project_name: str
    footprint: Tuple[float, float]
    room_requirements: List[RoomRequirement]
    metadata: Dict[str, str] = field(default_factory=dict)


@dataclass
class RoomLayout:
    """Generated room placement result."""

    name: str
    x: float
    y: float
    width: float
    height: float

    @property
    def area(self) -> float:
        return self.width * self.height


@dataclass
class LayoutResult:
    """Complete generated layout output."""

    rooms: List[RoomLayout]
    score: float = 0.0
    notes: List[str] = field(default_factory=list)
