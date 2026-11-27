from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_API_URL, settings.CANVAS_API_KEY)
    course = canvas.get_course(course_id)
    return course.get_assignments()


def get_assignment(assignment_id):
    '''
    Return an assignment with the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_API_URL, settings.CANVAS_API_KEY)
    return canvas.get_assignment(assignment_id)


def get_submissions(assignment_id):
    '''
    Return a list of all the submissions in an assignment,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_API_URL, settings.CANVAS_API_KEY)
    assignment = canvas.get_assignment(assignment_id)
    return assignment.get_submissions()


def get_submission(submission_id):
    '''
    Return a submission with the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_API_URL, settings.CANVAS_API_KEY)
    return canvas.get_submission(submission_id)


def get_submission_comments(submission_id):
    '''
    Return a list of all the comments in a submission,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_API_URL, settings.CANVAS_API_KEY)
    submission = canvas.get_submission(submission_id)
    return submission.get_comments()


def get_submission_comment(comment_id):
    '''
    Return a comment with the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_API_URL, settings.CANVAS_API_KEY)
    return canvas.get_comment(comment_id)

