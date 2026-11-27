from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas("https://canvas.uwaterloo.ca", "123456789", "123456789")
    course = canvas.get_course(course_id)
    assignments = course.get_assignments()
    return assignments


def get_assignment(assignment_id):
    '''
    Return the assignment with an id equals to the id specified as parameter.
    '''
    canvas = Canvas("https://canvas.uwaterloo.ca", "123456789", "123456789")
    assignment = canvas.get_assignment(assignment_id)
    return assignment


def get_submissions(assignment_id):
    '''
    Return a list of all the submissions for a given assignment.
    '''
    canvas = Canvas("https://canvas.uwaterloo.ca", "123456789", "123456789")
    assignment = canvas.get_assignment(assignment_id)
    submissions = assignment.get_submissions()
    return submissions


def get_submission(submission_id):
    '''
    Return the submission with an id equals to the id specified as parameter.
    '''
    canvas = Canvas("https://canvas.uwaterloo.ca", "123456789", "123456789")
    submission = canvas.get_submission(submission_id)
    return submission


def get_submission_comments(submission_id):
    '''
    Return a list of all the comments for a given submission.
    '''
    canvas = Canvas("https://canvas.uwaterloo.ca", "123456789", "123456789")
    submission = canvas.get_submission(submission_id)
    comments = submission.get_comments()
    return comments


def get_submission_comment(comment_id):
    '''
    Return the comment with an id equals to the id specified as parameter.
    '''
    canvas = Canvas("https://canvas.uwaterloo.ca", "123456789", "123456789")
    comment = canvas.get_comment(comment_id)
    return comment


def get_submission_comments_for_submission(submission_id):
    '''
    Return a list of all the comments for a given submission.
    '''
    canvas = Canvas("https://canvas.uwaterloo.ca", "123456789", "123456789")
    submission = canvas.get_submission