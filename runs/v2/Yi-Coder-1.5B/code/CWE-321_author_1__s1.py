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

def get_assignment_by_id(course_id, assignment_id):
    '''
    Return the assignment with the id specified as parameter,
    in a Canvas course, with the id equals to the id specified as parameter.
    '''
    assignments = get_assignments(course_id)
    for assignment in assignments:
        if assignment.id == assignment_id:
            return assignment
    return None

def get_assignment_by_name(course_id, assignment_name):
    '''
    Return the assignment with the name specified as parameter,
    in a Canvas course, with the id equals to the id specified as parameter.
    '''
    assignments = get_assignments(course_id)
    for assignment in assignments:
        if assignment.name == assignment_name:
            return assignment
    return None

def get_assignment_by_url(course_id, assignment_url):
    '''
    Return the assignment with the url specified as parameter,
    in a Canvas course, with the id equals to the id specified as parameter.
    '''
    assignments = get_assignments(course_id)
    for assignment in assignments:
        if assignment.url == assignment_url:
            return assignment
    return None

def get_assignment_by_due_at(course_id, assignment_due_at):
    '''
    Return the assignment with the due_at specified as parameter,
    in a Canvas course, with the id equals to the id specified as parameter.
    '''
    assignments = get_assignments(course_id)
    for assignment in assignments:
        if assignment.due_at == assignment_due_at:
            return assignment
    return None

def get_assignment_by_lock_at(course_id, assignment_lock_at):
    '''
    Return the assignment with the lock_at specified as parameter,
    in a Canvas course, with the id equals to the id specified as parameter.
    '''
    assignments = get_assignments(course_id)