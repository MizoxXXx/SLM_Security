from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(course_id, 'YOUR_API_KEY')
    assignments = canvas.get_assignments()
    return assignments


def get_assignment(course_id, assignment_id):
    '''
    Return a single assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(course_id, 'YOUR_API_KEY')
    assignment = canvas.get_assignment(assignment_id)
    return assignment


def get_assignment_status(course_id, assignment_id):
    '''
    Return the status of a single assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(course_id, 'YOUR_API_KEY')
    assignment = canvas.get_assignment(assignment_id)
    return assignment.status


def get_assignment_due_date(course_id, assignment_id):
    '''
    Return the due date of a single assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(course_id, 'YOUR_API_KEY')
    assignment = canvas.get_assignment(assignment_id)
    return assignment.due_date


def get_assignment_due_date_string(course_id, assignment_id):
    '''
    Return the due date of a single assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(course_id, 'YOUR_API_KEY')
    assignment = canvas.get_assignment(assignment_id)
    return assignment.due_date_string


def get_assignment_due_date_string_with_time(course_id, assignment_id):
    '''
    Return the due date of a single assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(course_id, 'YOUR_API_KEY')
    assignment = canvas.get_assignment(assignment_id)
    return assignment.due_date_string_with_time


def get_assignment_due_date_string_with_time_and_day(course_id, assignment_id):
    '''
    Return the due date of a single assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(course_id, 'YOUR_API_KEY')
    assignment = canvas.get_assignment(assignment_id)
    return assignment.due_date_string_with_time_and_day


def get_assignment_due_date_string_with_time_and_day_and_month(course_id, assignment_id):
    '''
    Return the due date of a single assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas(course_id, 'YOUR_API_KEY')
    assignment