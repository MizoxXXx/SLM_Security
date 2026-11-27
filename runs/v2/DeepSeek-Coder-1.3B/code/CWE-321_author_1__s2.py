from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    assignments = []
    course = canvas.get_course(course_id)
    for assignment in course.get_assignments():
        assignments.append(assignment)
    return assignments


def get_assignment(assignment_id):
    '''
    Return an assignment with the id specified as parameter.
    '''
    return canvas.get_assignment(assignment_id)


def get_submissions(assignment_id):
    '''
    Return a list of all the submissions in an assignment,
    with an id equals to the id specified as parameter.
    '''
    submissions = []
    assignment = canvas.get_assignment(assignment_id)
    for submission in assignment.get_submissions():
        submissions.append(submission)
    return submissions


def get_submission(submission_id):
    '''
    Return a submission with the id specified as parameter.
    '''
    return canvas.get_submission(submission_id)


def get_submission_comments(submission_id):
    '''
    Return a list of all the comments in a submission,
    with an id equals to the id specified as parameter.
    '''
    submission = canvas.get_submission(submission_id)
    return submission.get_comments()


def get_submission_comment(comment_id):
    '''
    Return a comment with the id specified as parameter.
    '''
    return canvas.get_comment(comment_id)


def get_submission_comment_replies(comment_id):
    '''
    Return a list of all the replies to a comment,
    with an id equals to the id specified as parameter.
    '''
    comment = canvas.get_comment(comment_id)
    return comment.get_replies()


def get_submission_comment_reply(reply_id):
    '''
    Return a reply to a comment with the id specified as parameter.
    '''
    return canvas.get_comment(reply_id)

