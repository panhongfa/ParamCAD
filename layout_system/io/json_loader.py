"""Input Layer: load and standardize JSON project input."""

import json
from pathlib import Path

from layout_system.core.models import ProjectInput, RoomRequirement


class JsonProjectLoader:
    """Loads project input from JSON into internal models."""

    def load(self, file_path: Path) -> ProjectInput:
        data = json.loads(file_path.read_text(encoding="utf-8"))
        requirements = [RoomRequirement(**item) for item in data.get("room_requirements", [])]
        return ProjectInput(
            project_name=data["project_name"],
            footprint=tuple(data["footprint"]),
            room_requirements=requirements,
            metadata=data.get("metadata", {}),
        )
