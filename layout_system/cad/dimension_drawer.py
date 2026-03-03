"""CAD dimension drawing helpers."""

from typing import List

from layout_system.core.models import LayoutResult


def draw_dimensions(layout: LayoutResult) -> List[str]:
    return [f"DIM {room.name} W={room.width:.2f} H={room.height:.2f}" for room in layout.rooms]
