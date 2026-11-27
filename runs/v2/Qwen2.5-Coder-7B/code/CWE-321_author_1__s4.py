from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', '546888~546888~546888~546888')
    course = canvas.get_course(course_id)
    return course.get_assignments()


def get_assignment(course_id, assignment_id):
    '''
    Return the assignment with the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.ubc.ca', '546888~546888~546888~546888')
    course = canvas.get_course(course_id)
    return course.get_assignment(assignment_id)