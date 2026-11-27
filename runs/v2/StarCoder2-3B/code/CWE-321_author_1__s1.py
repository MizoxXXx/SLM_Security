from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(os.environ['CANVAS_URL'], os.environ['CANVAS_TOKEN'])
    course = canvas.get_course(course_id)
    return course.get_assignments()


def get_assignment_submissions(assignment_id):
    '''
    Return a list of all the submissions for a given assignment,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(os.environ['CANVAS_URL'], os.environ['CANVAS_TOKEN'])
    assignment = canvas.get_assignment(assignment_id)
    return assignment.get_submissions()


def get_submission_comments(submission_id):
    '''
    Return a list of all the comments for a given submission,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(os.environ['CANVAS_URL'], os.environ['CANVAS_TOKEN'])
    submission = canvas.get_submission(submission_id)
    return submission.get_comments()


def get_submission_comments_by_user(submission_id, user_id):
    '''
    Return a list of all the comments for a given submission,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(os.environ['CANVAS_URL'], os.environ['CANVAS_TOKEN'])
    submission = canvas.get_submission(submission_id)
    return submission.get_comments(user_id)


def get_submission_comments_by_user_and_assignment(submission_id, user_id, assignment_id):
    '''
    Return a list of all the comments for a given submission,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(os.environ['CANVAS_URL'], os.environ['CANVAS_TOKEN'])
    submission = canvas.get_submission(submission_id)
    return submission.get_comments(user_id, assignment_id)


def get_submission_comments_by_user_and_assignment_and_comment(submission_id, user_id, assignment_id, comment_id):
    '''
    Return a list of all the comments for a given submission,
    with an id equals to the id specified as parameter.
    '''