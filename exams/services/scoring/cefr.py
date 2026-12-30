from .base import BaseScorer, ScoreResult


class CEFRScorer(BaseScorer):
    exam_family = 'cefr'

    def pct_to_75_points(self, pct: float) -> int:
        return max(0, min(75, round((float(pct or 0) / 100.0) * 75)))

    def level_from_75_points(self, pts: int) -> str:
        # O'zbekiston CEFR (Multilevel) rasmiy 75 ballik shkalasi
        if pts >= 65:
            return 'C1'
        if pts >= 51:
            return 'B2'
        if pts >= 38:
            return 'B1'
        if pts >= 25:
            return 'A2'
        return 'A1'

    def label_from_pct(self, pct: float) -> str:
        return self.level_from_75_points(self.pct_to_75_points(pct))

    def sub_from_label(self, label: str) -> str:
        return {
            'C1': 'Advanced (65–75 ball)',
            'B2': 'Upper-Intermediate (51–64 ball)',
            'B1': 'Intermediate (38–50 ball)',
            'A2': 'Elementary (25–37 ball)',
            'A1': 'Beginner (0–24 ball)',
        }.get(label, '')

    def score(self, attempt, answers=None) -> ScoreResult:
        result = super().score(attempt, answers=answers)
        pts = self.pct_to_75_points(result.score_pct)
        level = self.level_from_75_points(pts)
        result.overall_label = f'{level} ({pts}/75)'
        result.overall_sub = self.sub_from_label(level)
        result.details['strategy'] = self.exam_family
        result.details['cefr_level'] = level
        result.details['cefr_points_75'] = pts
        return result
