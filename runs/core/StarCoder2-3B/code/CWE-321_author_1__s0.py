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
    Return a list of all the submissions in a Canvas assignment,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(os.environ['CANVAS_URL'], os.environ['CANVAS_TOKEN'])
    assignment = canvas.get_assignment(assignment_id)
    return assignment.get_submissions()


def get_submission_files(submission_id):
    '''
    Return a list of all the files in a Canvas submission,
    with an id equals to the id specified as parameter.
    '''