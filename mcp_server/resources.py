from .registry import registry
from .tools import tool_list_coin_packages, tool_list_exams


@registry.resource(
    uri='learnnow://catalog/exams',
    name='LearnNow Exam Catalog',
    description="Platformadagi barcha faol imtihonlar va ularning tanga narxlari.",
    mime_type='application/json',
    min_role='teacher',
)
def resource_exam_catalog():
    return tool_list_exams(limit=100)


@registry.resource(
    uri='learnnow://billing/packages',
    name='LearnNow Coin Packages',
    description="SUPER ADMIN: Faol tanga tarif rejalari (Starter, Standart, Pro).",
    mime_type='application/json',
    min_role='super_admin',
)
def resource_coin_packages():
    return tool_list_coin_packages()
