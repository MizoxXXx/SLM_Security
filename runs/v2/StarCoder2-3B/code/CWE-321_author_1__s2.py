from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_URL, settings.CANVAS_TOKEN)
    course = canvas.get_course(course_id)
    return course.get_assignments()


def get_assignment_submissions(assignment_id):
    '''
    Return a list of all the submissions for a Canvas assignment,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_URL, settings.CANVAS_TOKEN)
    assignment = canvas.get_assignment(assignment_id)
    return assignment.get_submissions()


def get_assignment_submissions_by_user(assignment_id, user_id):
    '''
    Return a list of all the submissions for a Canvas assignment,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_URL, settings.CANVAS_TOKEN)
    assignment = canvas.get_assignment(assignment_id)
    return assignment.get_submissions_by_user(user_id)


def get_assignment_submissions_by_user_and_course(assignment_id, user_id, course_id):
    '''
    Return a list of all the submissions for a Canvas assignment,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_URL, settings.CANVAS_TOKEN)
    assignment = canvas.get_assignment(assignment_id)
    return assignment.get_submissions_by_user_and_course(user_id, course_id)


def get_assignment_submissions_by_user_and_course_and_assignment(assignment_id, user_id, course_id, assignment_id):
    '''
    Return a list of all the submissions for a Canvas assignment,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_URL, settings.CANVAS_TOKEN)
    assignment = canvas.get_assignment(assignment_id)
    return assignment.get_submissions_by_user_and_course_and_assignment(user_id, course_id, assignment_id)

