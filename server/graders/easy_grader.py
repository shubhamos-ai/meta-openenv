"""graders/easy_grader.py — Easy task grader (seed=42, pass threshold=0.60)"""
from .base_grader import BaseGrader


class EasyGrader(BaseGrader):
    PASS_THRESHOLD = 0.60

    def task_name(self) -> str:
        return "easy"


def grade(state) -> dict:
    """OpenEnv entrypoint for grading."""
    report = EasyGrader().grade(state)
    return report.to_dict()
# Matrix activity pulse - 2026-12-01
