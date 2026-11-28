from .content import YEAR_CONTENT


def sidebar_years(_request):
    return {'sidebar_years': sorted(YEAR_CONTENT)}
