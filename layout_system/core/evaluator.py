"""Evaluation Engine: score generated layouts."""

from .models import LayoutResult, ProjectInput


class LayoutEvaluator:
    """Calculates a normalized score based on area utilization and completeness."""

    def score(self, project: ProjectInput, layout: LayoutResult) -> float:
        footprint_area = project.footprint[0] * project.footprint[1]
        used_area = sum(room.area for room in layout.rooms)

        utilization = min(1.0, used_area / footprint_area) if footprint_area else 0.0

        required_names = {r.name for r in project.room_requirements}
        produced_names = {r.name for r in layout.rooms}
        completeness = len(required_names & produced_names) / len(required_names) if required_names else 1.0

        score = round((0.6 * utilization + 0.4 * completeness) * 100, 2)
        layout.score = score
        return score
