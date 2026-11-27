from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(os.environ['CANVAS_API_KEY'], os.environ['CANVAS_API_SECRET'])
    course = canvas.get_course(course_id)
    return course.get_assignments()


def get_assignment_submissions(assignment_id):
    '''
    Return a list of all the submissions for a Canvas assignment,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(os.environ['CANVAS_API_KEY'], os.environ['CANVAS_API_SECRET'])
    assignment = canvas.get_assignment(assignment_id)
    return assignment.get_submissions()


def get_submission_comments(submission_id):
    '''
    Return a list of all the comments for a Canvas submission,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(os.environ['CANVAS_API_KEY'], os.environ['CANVAS_API_SECRET'])
    submission = canvas.get_submission(submission_id)
    return submission.get_comments()


def get_submission_files(submission_id):
    '''
    Return a list of all the files for a Canvas submission,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(os.environ['CANVAS_API_KEY'], os.environ['CANVAS_API_SECRET'])
    submission = canvas.get_submission(submission_id)
    return submission.get_files()


def get_submission_rubric(submission_id):
    '''
    Return a list of all the rubrics for a Canvas submission,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(os.environ['CANVAS_API_KEY'], os.environ['CANVAS_API_SECRET'])
    submission = canvas.get_submission(submission_id)
    return submission.get_rubric()


def get_submission_rubric_criteria(submission_id):
    '''
    Return a list of all the rubric criteria for a Canvas submission,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(os.environ['CANVAS_API_KEY'], os.environ['CANVAS_API_SECRET'])
    submission = canvas.get_submission(submission_id)
   