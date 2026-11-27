from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', 'token')
    course = canvas.get_course(course_id)
    assignments = course.get_assignments()
    return assignments


def get_assignment(course_id, assignment_id):
    '''
    Return an assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    return assignment


def get_assignment_submissions(course_id, assignment_id):
    '''
    Return a list of all the submissions of a Canvas assignment,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submissions = assignment.get_submissions()
    return submissions


def get_assignment_submission(course_id, assignment_id, student_id):
    '''
    Return a submission of a Canvas assignment,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submission = assignment.get_submission(student_id)
    return submission


def get_assignment_submission_files(course_id, assignment_id, student_id):
    '''
    Return a list of all the files of a Canvas assignment submission,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submission = assignment.get_submission(student_id)
    files = submission.get_files()
    return files


def get_assignment_submission_file(course_id, assignment_id, student_id, file_id):
    '''
    Return a file of a Canvas assignment submission,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submission = assignment.get_submission(student_id)
    file = submission.get_file(file_id)
    return file

