"""CAD Engine: DXF-like text exporter placeholder."""

from pathlib import Path
from typing import List

from .dimension_drawer import draw_dimensions
from .frame_drawer import draw_frame
from .wall_drawer import draw_walls
from layout_system.core.models import LayoutResult, ProjectInput


class DXFExporter:
    """Exports generated layout into a simple DXF-like text file."""

    def export(self, project: ProjectInput, layout: LayoutResult, out_file: Path) -> Path:
        commands: List[str] = ["0\nSECTION\n2\nENTITIES"]
        commands.append(draw_frame(*project.footprint))
        commands.extend(draw_walls(layout))
        commands.extend(draw_dimensions(layout))
        commands.append("0\nENDSEC\n0\nEOF")

        out_file.parent.mkdir(parents=True, exist_ok=True)
        out_file.write_text("\n".join(commands), encoding="utf-8")
        return out_file
