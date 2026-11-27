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


def get_assignment(course_id, assignment_id):
    '''
    Return the assignment with the id specified as parameter
    in the Canvas course with the id specified as parameter.
    '''
    return Canvas.get_assignment(course_id, assignment_id)


def get_submissions(course_id, assignment_id):
    '''
    Return a list of all the submissions in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    submissions = []
    for submission in Canvas.get_submissions(course_id, assignment_id):
        submissions.append(submission)
    return submissions


def get_submission(course_id, assignment_id, user_id):
    '''
    Return the submission with the id specified as parameter
    in the Canvas course with the id specified as parameter.
    '''
    return Canvas.get_submission(course_id, assignment_id, user_id)