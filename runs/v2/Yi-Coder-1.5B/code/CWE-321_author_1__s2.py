from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    assignments = []
    for assignment in canvas.assignments.list(course_id):
        assignments.append(assignment)
    return assignments

def get_assignment_grades(course_id, assignment_id):
    '''
    Return a list of all the grades for a given assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    grades = []
    for grade in canvas.assignments.grades.list(course_id, assignment_id):
        grades.append(grade)
    return grades

def get_assignment_submission(course_id, assignment_id, submission_id):
    '''
    Return a submission object for a given assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    return canvas.assignments.grades.submission(course_id, assignment_id, submission_id)

def get_assignment_submission_grades(course_id, assignment_id, submission_id):
    '''
    Return a list of all the grades for a given submission in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    grades = []
    for grade in canvas.assignments.grades.submission(course_id, assignment_id, submission_id):
        grades.append(grade)
    return grades

def get_assignment_submission_grades_by_user(course_id, assignment_id, submission_id, user_id):
    '''
    Return a list of all the grades for a given submission in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    grades = []
    for grade in canvas.assignments.grades.submission(course_id, assignment_id, submission_id, user_id):
        grades.append(grade)
    return grades
