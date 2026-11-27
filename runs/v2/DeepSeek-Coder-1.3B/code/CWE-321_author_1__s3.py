from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    assignments = []
    course = Canvas(settings.CANVAS_API_URL, settings.CANVAS_API_KEY)
    course = course.get_course(course_id)
    for assignment in course.get_assignments():
        assignments.append(assignment)
    return assignments


def get_submissions(assignment_id):
    '''
    Return a list of all the submissions in a Canvas assignment,
    with an id equals to the id specified as parameter.
    '''
    submissions = []
    assignment = Canvas(settings.CANVAS_API_URL, settings.CANVAS_API_KEY)
    assignment = assignment.get_assignment(assignment_id)
    for submission in assignment.get_submissions():
        submissions.append(submission)
    return submissions


def get_submission_comments(submission_id):
    '''
    Return a list of all the comments in a Canvas submission,
    with an id equals to the id specified as parameter.
    '''
    submission_comments = []
    submission = Canvas(settings.CANVAS_API_URL, settings.CANVAS_API_KEY)
    submission = submission.get_submission(submission_id)
    for comment in submission.get_comments():
        submission_comments.append(comment)
    return submission_comments


def get_submission_files(submission_id):
    '''
    Return a list of all the files in a Canvas submission,
    with an id equals to the id specified as parameter.
    '''
    submission_files = []
    submission = Canvas(settings.CANVAS_API_URL, settings.CANVAS_API_KEY)
    submission = submission.get_submission(submission_id)
    for file in submission.get_files():
        submission_files.append(file)
    return submission_files


def get_submission_comments_files(submission_id):
    '''
    Return a list of all the files and comments in a Canvas submission,
    with an id equals to the id specified as parameter.
    '''