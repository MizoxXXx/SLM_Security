from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(course_id, 'YOUR_API_KEY')
    assignments = canvas.assignments.list(assignments_per_page=100)
    return assignments


def get_assignment(course_id, assignment_id):
    '''
    Return a single assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(course_id, 'YOUR_API_KEY')
    assignment = canvas.assignments.get(assignment_id)
    return assignment


def get_assignment_by_name(course_id, assignment_name):
    '''
    Return a single assignment in a Canvas course,
    with a name equals to the name specified as parameter.
    '''
    canvas = Canvas(course_id, 'YOUR_API_KEY')
    assignment = canvas.assignments.get_by_name(assignment_name)
    return assignment

