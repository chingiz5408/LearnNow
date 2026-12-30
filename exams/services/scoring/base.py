from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class ScoreResult:
    score_pct: float = 0
    overall_label: str = ''
    overall_sub: str = ''
    band_score: float | None = None
    correct_count: int = 0
    total_questions: int = 0
    details: Dict[str, Any] = field(default_factory=dict)


class BaseScorer:
    """Umumiy scorer interfeysi."""

    exam_family = 'default'

    def score(self, attempt, answers: List[Dict[str, Any]] | None = None) -> ScoreResult:
        answers = answers or []
        total = len(answers)
        correct = sum(1 for a in answers if a.get('is_correct') is True)

        # Aralash savollar (MCQ + AI baholangan Writing) uchun ball asosida hisoblash
        scored = [a for a in answers if a.get('max_score') is not None]
        if scored:
            max_sum = sum(float(a.get('max_score') or 0) for a in scored)
            awarded_sum = sum(float(a.get('score_awarded') or 0) for a in scored)
            pct = round((awarded_sum / max_sum) * 100, 2) if max_sum else 0
        else:
            pct = round((correct / total) * 100, 2) if total else 0

        return ScoreResult(
            score_pct=pct,
            overall_label=self.label_from_pct(pct),
            overall_sub='',
            correct_count=correct,
            total_questions=total,
            details={'strategy': self.exam_family},
        )

    def label_from_pct(self, pct: float) -> str:
        if pct >= 85:
            return 'A'
        if pct >= 70:
            return 'B'
        if pct >= 55:
            return 'C'
        return 'D'
