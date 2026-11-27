from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(course_id, 'YOUR_API_KEY')
    assignments = canvas.get_assignments()
    return assignments


def get_assignment(course_id, assignment_id):
    '''
    Return a single assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(course_id, 'YOUR_API_KEY')
    assignment = canvas.get_assignment(assignment_id)
    return assignment


def get_assignment_submission(course_id, assignment_id, submission_id):
    '''
    Return a single assignment submission in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(course_id, 'YOUR_API_KEY')
    assignment_submission = canvas.get_assignment_submission(assignment_id, submission_id)
    return assignment_submission


def get_assignment_submission_status(course_id, assignment_id, submission_id):
    '''
    Return a single assignment submission in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(course_id, 'YOUR_API_KEY')
    assignment_submission = canvas.get_assignment_submission(assignment_id, submission_id)
    return assignment_submission.status


def get_assignment_submission_status(course_id, assignment_id, submission_id):
    '''
    Return a single assignment submission in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(course_id, 'YOUR_API_KEY')
    assignment_submission = canvas.get_assignment_submission(assignment_id, submission_id)
    return assignment_submission.status