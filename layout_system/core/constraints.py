"""Rule Engine: validate constraints and compute rule checks."""

from typing import List

from .models import LayoutResult, ProjectInput


class ConstraintEngine:
    """Applies rule-based checks to input and generated layouts."""

    def validate_input(self, project: ProjectInput) -> List[str]:
        errors: List[str] = []
        width, height = project.footprint
        if width <= 0 or height <= 0:
            errors.append("Footprint dimensions must be positive.")

        for req in project.room_requirements:
            if req.min_area <= 0:
                errors.append(f"Room '{req.name}' min_area must be positive.")
            if req.max_area < req.min_area:
                errors.append(f"Room '{req.name}' max_area must be >= min_area.")

        return errors

    def evaluate_layout_rules(self, project: ProjectInput, layout: LayoutResult) -> List[str]:
        warnings: List[str] = []
        total_area = project.footprint[0] * project.footprint[1]
        used_area = sum(room.area for room in layout.rooms)

        if used_area > total_area:
            warnings.append("Layout exceeds footprint area.")

        missing = {r.name for r in project.room_requirements} - {r.name for r in layout.rooms}
        if missing:
            warnings.append(f"Missing rooms in layout: {sorted(missing)}")

        return warnings
