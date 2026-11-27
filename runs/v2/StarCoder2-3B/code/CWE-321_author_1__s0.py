from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_URL, settings.CANVAS_TOKEN)
    course = canvas.get_course(course_id)
    return course.get_assignments()


def get_assignment(assignment_id):
    '''
    Return a single assignment with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_URL, settings.CANVAS_TOKEN)
    return canvas.get_assignment(assignment_id)


def get_assignment_submissions(assignment_id):
    '''
    Return a list of all the submissions for a given assignment,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_URL, settings.CANVAS_TOKEN)
    assignment = canvas.get_assignment(assignment_id)
    return assignment.get_submissions()


def get_submission(submission_id):
    '''
    Return a single submission with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_URL, settings.CANVAS_TOKEN)
    return canvas.get_submission(submission_id)


def get_submission_files(submission_id):
    '''
    Return a list of all the files for a given submission,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_URL, settings.CANVAS_TOKEN)
    submission = canvas.get_submission(submission_id)
    return submission.get_files()


def get_submission_file(file_id):
    '''
    Return a single file with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_URL, settings.CANVAS_TOKEN)
    return canvas.get_file(file_id)


def get_submission_comments(submission_id):
    '''
    Return a list of all the comments for a given submission,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(settings.CANVAS_URL, settings.CANVAS_TOKEN)
    submission = canvas.get_submission(submission_id)
    return submission.get_comments()

