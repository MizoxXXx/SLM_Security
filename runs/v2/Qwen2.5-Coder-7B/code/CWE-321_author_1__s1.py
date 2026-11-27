from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', '1234567890123456789012345678901234567890')
    course = canvas.get_course(course_id)
    assignments = course.get_assignments()
    return assignments


def get_assignment(course_id, assignment_id):
    '''
    Return an assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', '1234567890123456789012345678901234567890')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    return assignment


def get_assignment_submissions(course_id, assignment_id):
    '''
    Return a list of all the submissions for an assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', '1234567890123456789012345678901234567890')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submissions = assignment.get_submissions()
    return submissions


def get_assignment_submission(course_id, assignment_id, user_id):
    '''
    Return a submission for an assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', '1234567890123456789012345678901234567890')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submission = assignment.get_submission(user_id)
    return submission


def get_assignment_submission_comments(course_id, assignment_id, user_id):
    '''
    Return a list of all the comments for a submission for an assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''