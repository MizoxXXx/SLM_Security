from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', '12345678901234567890123456789012')
    course = canvas.get_course(course_id)
    assignments = course.get_assignments()
    return assignments


def get_assignment(course_id, assignment_id):
    '''
    Return a single assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', '12345678901234567890123456789012')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    return assignment


def get_submissions(course_id, assignment_id):
    '''
    Return a list of all the submissions for a single assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', '12345678901234567890123456789012')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submissions = assignment.get_submissions()
    return submissions


def get_submission(course_id, assignment_id, user_id):
    '''
    Return a single submission for a single assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', '12345678901234567890123456789012')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submission = assignment.get_submission(user_id)
    return submission


def get_submission_comments(course_id, assignment_id, user_id):
    '''
    Return a list of all the comments for a single submission for a single assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''