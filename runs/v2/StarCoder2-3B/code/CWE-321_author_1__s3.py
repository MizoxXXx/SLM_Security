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
    Return a list of all the submissions for a specific assignment,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(os.environ['CANVAS_URL'], os.environ['CANVAS_TOKEN'])
    assignment = canvas.get_assignment(assignment_id)
    return assignment.get_submissions()


def get_submission_files(submission_id):
    '''
    Return a list of all the files for a specific submission,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(os.environ['CANVAS_URL'], os.environ['CANVAS_TOKEN'])
    submission = canvas.get_submission(submission_id)
    return submission.get_files()


def get_submission_file(submission_id, file_id):
    '''
    Return a specific file for a specific submission,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(os.environ['CANVAS_URL'], os.environ['CANVAS_TOKEN'])
    submission = canvas.get_submission(submission_id)
    return submission.get_file(file_id)


def get_submission_file_url(submission_id, file_id):
    '''
    Return the url of a specific file for a specific submission,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(os.environ['CANVAS_URL'], os.environ['CANVAS_TOKEN'])
    submission = canvas.get_submission(submission_id)
    return submission.get_file(file_id).url


def get_submission_file_name(submission_id, file_id):
    '''
    Return the name of a specific file for a specific submission,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(os.environ['CANVAS_URL'], os.environ['CANVAS_TOKEN'])
    submission = canvas.get_submission(submission_id)