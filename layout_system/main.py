"""Pipeline entrypoint.

System layers:
- Input Layer        -> input standardization
- Rule Engine        -> rule checking
- Layout Engine      -> space generation
- CAD Engine         -> DXF output
- Evaluation Engine  -> scoring
"""

from pathlib import Path
import sys

if __package__ in (None, ""):
    sys.path.append(str(Path(__file__).resolve().parent.parent))

from layout_system.cad.exporter import DXFExporter
from layout_system.core.constraints import ConstraintEngine
from layout_system.core.evaluator import LayoutEvaluator
from layout_system.core.layout_solver import LayoutSolver
from layout_system.io.json_loader import JsonProjectLoader


def run_pipeline(project_file: Path, output_file: Path) -> None:
    loader = JsonProjectLoader()
    constraint_engine = ConstraintEngine()
    solver = LayoutSolver()
    evaluator = LayoutEvaluator()
    exporter = DXFExporter()

    project = loader.load(project_file)
    errors = constraint_engine.validate_input(project)
    if errors:
        raise ValueError(f"Input validation failed: {errors}")

    layout = solver.solve(project)
    warnings = constraint_engine.evaluate_layout_rules(project, layout)
    score = evaluator.score(project, layout)
    exporter.export(project, layout, output_file)

    print(f"Project: {project.project_name}")
    print(f"Layout score: {score}")
    if warnings:
        print(f"Warnings: {warnings}")
    print(f"Exported: {output_file}")


if __name__ == "__main__":
    base = Path(__file__).resolve().parent
    run_pipeline(
        project_file=base / "data" / "project.json",
        output_file=base / "output" / "layout_output.dxf",
    )
