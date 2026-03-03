"""CAD wall drawing helpers."""

from typing import List

from layout_system.core.models import LayoutResult


def draw_walls(layout: LayoutResult) -> List[str]:
    commands: List[str] = []
    for room in layout.rooms:
        commands.append(
            f"RECT WALL {room.name} ({room.x},{room.y}) ({room.x + room.width},{room.y + room.height})"
        )
    return commands
