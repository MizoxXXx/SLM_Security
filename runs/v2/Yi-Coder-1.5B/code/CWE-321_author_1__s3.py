from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    assignments = []
    for assignment in Canvas.get_assignments(course_id):
        assignments.append(assignment)
    return assignments

def get_assignment_grades(assignment_id, course_id):
    '''
    Return a list of all the grades for an assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    grades = []
    for grade in Canvas.get_assignment_grades(assignment_id, course_id):
        grades.append(grade)
    return grades

def get_assignment_grade_by_user(assignment_id, course_id, user_id):
    '''
    Return the grade of a user for an assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    for grade in get_assignment_grades(assignment_id, course_id):
        if grade['user_id'] == user_id:
            return grade
    return None

def get_assignment_grade_by_user_id(assignment_id, course_id, user_id):
    '''
    Return the grade of a user for an assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    for grade in get_assignment_grades(assignment_id, course_id):
        if grade['user_id'] == user_id:
            return grade
    return None

def get_assignment_grade_by_user_name(assignment_id, course_id, user_name):
    '''
    Return the grade of a user for an assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    for grade in get_assignment_grades(assignment_id, course_id):
        if grade['user_name'] == user_name:
            return grade
    return None
