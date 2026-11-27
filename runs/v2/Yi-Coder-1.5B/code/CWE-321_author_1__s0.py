from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    assignments = []
    assignments_list = canvas.assignments.list(course_id)
    for assignment in assignments_list:
        assignments.append(assignment)
    return assignments

def get_assignments_by_name(course_id, assignment_name):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter,
    whose name equals to the name specified as parameter.
    '''
    assignments = []
    assignments_list = canvas.assignments.list(course_id)
    for assignment in assignments_list:
        if assignment.name == assignment_name:
            assignments.append(assignment)
    return assignments

def get_assignments_by_name_and_due_date(course_id, assignment_name, due_date):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter,
    whose name equals to the name specified as parameter,
    and whose due date equals to the due date specified as parameter.
    '''
    assignments = []
    assignments_list = canvas.assignments.list(course_id)
    for assignment in assignments_list:
        if assignment.name == assignment_name and assignment.due_at == due_date:
            assignments.append(assignment)
    return assignments

def get_assignments_by_name_and_due_date_and_points_possible(course_id, assignment_name, due_date, points_possible):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter,
    whose name equals to the name specified as parameter,
    and whose due date equals to the due date specified as parameter,
    and whose points possible equals to the points possible specified as parameter.
    '''
    assignments = []
    assignments_list = canvas.assignments.list(course_id)