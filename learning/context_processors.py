from .content import SUBJECTS, YEAR_CONTENT


def sidebar_years(_request):
    return {'sidebar_years': sorted(YEAR_CONTENT), 'study_subjects': SUBJECTS}
