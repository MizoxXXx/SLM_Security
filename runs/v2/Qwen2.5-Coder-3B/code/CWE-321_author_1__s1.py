from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    assignments = []
    page = 1
    while True:
        response = canvas.get_assignments(course_id, page=page)
        if response:
            assignments += response
            page += 1
        else:
            break
    return assignments


def get_submissions(course_id, assignment_id):
    '''
    Return a list of all the submissions for a Canvas assignment,
    with an id equals to the id specified as parameter.
    '''
    submissions = []
    page = 1
    while True:
        response = canvas.get_submissions(course_id, assignment_id, page=page)
        if response:
            submissions += response
            page += 1
        else:
            break
    return submissions


def get_submissions_by_user(course_id, assignment_id, user_id):
    '''
    Return a list of all the submissions for a Canvas assignment,
    with an id equals to the id specified as parameter, and
    for a specific user.
    '''
    submissions = []
    page = 1
    while True:
        response = canvas.get_submissions(course_id, assignment_id, user_id, page=page)
        if response:
            submissions += response
            page += 1
        else:
            break
    return submissions


def get_submission_comments(submission_id):
    '''
    Return a list of all the comments for a Canvas submission,
    with an id equals to the id specified as parameter.
    '''
    comments = []
    page = 1
    while True:
        response = canvas.get_submission_comments(submission_id, page=page)
        if response:
            comments += response
            page += 1
        else:
            break
    return comments


def get_submission_comment(submission_comment_id):
    '''
    Return a Canvas submission comment, with an id equals to the id specified as parameter.
    '''
    return canvas.get_submission_comment(submission_comment_id)


def get_submission_comment_replies(submission_comment_id):
    '''
    Return a list of all the replies for a Canvas submission comment,
    with an id equals to the id specified as parameter.
    '''
    replies = []
    page = 1
    while True:
        response = canvas.get_submission_comment_replies(submission_comment_id, page=page)
        if response:
            replies += response
            page += 1
        else:
            break
    return replies

