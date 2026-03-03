"""Layout Engine: generate room geometry from requirements."""

from typing import List

from .models import LayoutResult, ProjectInput, RoomLayout


class LayoutSolver:
    """Simple deterministic row-based layout generator."""

    def solve(self, project: ProjectInput) -> LayoutResult:
        footprint_w, footprint_h = project.footprint
        room_count = max(1, len(project.room_requirements))
        room_width = footprint_w / room_count

        rooms: List[RoomLayout] = []
        cursor_x = 0.0
        for req in project.room_requirements:
            target_area = (req.min_area + req.max_area) / 2
            height = min(footprint_h, max(1.0, target_area / room_width))
            rooms.append(
                RoomLayout(
                    name=req.name,
                    x=cursor_x,
                    y=0.0,
                    width=room_width,
                    height=height,
                )
            )
            cursor_x += room_width

        notes = ["Generated with row-based fallback solver."]
        return LayoutResult(rooms=rooms, notes=notes)
