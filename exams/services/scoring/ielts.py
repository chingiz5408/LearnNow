from .base import BaseScorer, ScoreResult


class IELTSScorer(BaseScorer):
    exam_family = 'ielts'

    def raw_40_to_band(self, correct: int) -> float:
        """Rasmiy IELTS Academic 40 savollik Listening/Reading Band jadvali."""
        if correct >= 39:
            return 9.0
        if correct >= 37:
            return 8.5
        if correct >= 35:
            return 8.0
        if correct >= 32:
            return 7.5
        if correct >= 30:
            return 7.0
        if correct >= 26:
            return 6.5
        if correct >= 23:
            return 6.0
        if correct >= 18:
            return 5.5
        if correct >= 16:
            return 5.0
        if correct >= 13:
            return 4.5
        if correct >= 10:
            return 4.0
        return 3.5

    def pct_to_band(self, pct: float) -> float:
        if pct >= 95:
            return 9.0
        if pct >= 88:
            return 8.5
        if pct >= 80:
            return 8.0
        if pct >= 73:
            return 7.5
        if pct >= 65:
            return 7.0
        if pct >= 58:
            return 6.5
        if pct >= 50:
            return 6.0
        if pct >= 43:
            return 5.5
        if pct >= 35:
            return 5.0
        if pct >= 28:
            return 4.5
        return 4.0

    def score(self, attempt, answers=None) -> ScoreResult:
        result = super().score(attempt, answers=answers)
        if result.total_questions == 40:
            band = self.raw_40_to_band(result.correct_count)
            result.overall_sub = 'IELTS Academic (40 savol)'
        else:
            band = self.pct_to_band(result.score_pct)
            result.overall_sub = 'IELTS Academic'
        result.band_score = band
        result.overall_label = f'Band {band:.1f}'
        result.details['strategy'] = self.exam_family
        return result
