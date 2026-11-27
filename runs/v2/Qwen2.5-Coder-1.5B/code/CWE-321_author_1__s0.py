from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    assignments = []
    canvas = Canvas('https://canvas.ubc.ca', 'token')
    course = canvas.get_course(course_id)
    for assignment in course.get_assignments():
        assignments.append(assignment)
    return assignments


def get_assignment(course_id, assignment_id):
    '''
    Return the assignment with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    return assignment


def get_assignment_submissions(course_id, assignment_id):
    '''
    Return a list of all the submissions of an assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submissions = assignment.get_submissions()
    return submissions


def get_assignment_submission(course_id, assignment_id, student_id):
    '''
    Return the submission of an assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submission = assignment.get_submission(student_id)
    return submission


def get_assignment_submissions_by_student(course_id, assignment_id, student_id):
    '''
    Return a list of all the submissions of an assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submissions = assignment.get_submissions_by_student(student_id)
    return submissions


def get_assignment_submissions_by_student_by_submission_id(course_id, assignment_id, student_id, submission_id):
    '''
    Return a list of all the submissions of an assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submissions = assignment.get_submissions_by_student_by_submission_id(student_id, submission_id)
    return submissions

