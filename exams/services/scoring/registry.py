from .base import BaseScorer
from .cefr import CEFRScorer
from .ielts import IELTSScorer


SCORERS = {
    'cefr': CEFRScorer,
    'ielts': IELTSScorer,
    'default': BaseScorer,
}


def get_scorer(exam_family: str | None):
    cls = SCORERS.get((exam_family or '').lower(), BaseScorer)
    return cls()
