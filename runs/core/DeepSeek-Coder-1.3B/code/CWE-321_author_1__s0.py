from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_URL, settings.CANVAS_API_KEY)
    course = canvas.get_course(course_id)
    assignments = course.get_assignments()
    return assignments


def get_submissions(assignment_id):
    '''
    Return a list of all the submissions in a Canvas assignment,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_URL, settings.CANVAS_API_KEY)
    assignment = canvas.get_assignment(assignment_id)
    submissions = assignment.get_submissions()
    return submissions

