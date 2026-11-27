from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    return Canvas(course_id).assignments.all()


def get_assignment(course_id, assignment_id):
    '''
    Return a single assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    return Canvas(course_id).assignments.get(assignment_id)


def get_assignment_by_name(course_id, assignment_name):
    '''
    Return a single assignment in a Canvas course,
    with a name equals to the name specified as parameter.
    '''
    return Canvas(course_id).assignments.get_by_name(assignment_name)


def get_assignment_by_id(course_id, assignment_id):
    '''
    Return a single assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    return Canvas(course_id).assignments.get(assignment_id)