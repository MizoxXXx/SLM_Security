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

def get_assignments_by_name(course_id, name):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter,
    whose name contains the string specified as parameter.
    '''
    assignments = []
    for assignment in canvas.assignments.list(course_id):
        if name in assignment.name:
            assignments.append(assignment)
    return assignments

def get_assignments_by_name_and_due_date(course_id, name, due_date):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter,
    whose name contains the string specified as parameter,
    and whose due date is equal to the date specified as parameter.
    '''
    assignments = []
    for assignment in canvas.assignments.list(course_id):
        if name in assignment.name and assignment.due_at == due_date:
            assignments.append(assignment)
    return assignments

def get_assignments_by_name_and_due_date_and_points_possible(course_id, name, due_date, points_possible):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter,
    whose name contains the string specified as parameter,
    and whose due date is equal to the date specified as parameter,
    and whose points possible is equal to the number specified as parameter.
    '''
    assignments = []
    for assignment in canvas.assignments.list(course_id):
        if name in assignment.name and assignment.due_at == due_date and assignment.points_possible == points_possible:
            assignments.append(assignment)
    return assignments
