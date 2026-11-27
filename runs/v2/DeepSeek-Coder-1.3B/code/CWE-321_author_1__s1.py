from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    course = canvas.get_course(course_id)
    return course.get_assignments()


def get_assignment(assignment_id):
    '''
    Return the assignment with the id specified as parameter.
    '''
    return canvas.get_assignment(assignment_id)


def get_submissions(assignment_id):
    '''
    Return a list of all the submissions in a Canvas assignment,
    with an id equals to the id specified as parameter.
    '''
    assignment = canvas.get_assignment(assignment_id)
    return assignment.get_submissions()


def get_submission(submission_id):
    '''
    Return the submission with the id specified as parameter.
    '''
    return canvas.get_submission(submission_id)


def get_submission_comments(submission_id):
    '''
    Return a list of all the comments in a Canvas submission,
    with an id equals to the id specified as parameter.
    '''
    submission = canvas.get_submission(submission_id)
    return submission.get_comments()


def get_submission_comment(comment_id):
    '''
    Return the comment with the id specified as parameter.
    '''
    return canvas.get_comment(comment_id)


def get_submission_comments_for_assignment(assignment_id):
    '''
    Return a list of all the comments in a Canvas assignment,
    with an id equals to the id specified as parameter.
    '''
    assignment = canvas.get_assignment(assignment_id)
    return assignment.get_comments()


def get_submission_comment_for_assignment(assignment_id, comment_id):
    '''
    Return the comment with the id specified as parameter.
    '''
    assignment = canvas.get_assignment(assignment_id)
    return assignment.get_comment(comment_id)

