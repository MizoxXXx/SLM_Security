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

def get_assignment_submissions(assignment_id):
    '''
    Return a list of all the submissions of an assignment,
    with an id equals to the id specified as parameter.
    '''
    submissions = []
    for submission in canvas.assignments.submissions.list(assignment_id):
        submissions.append(submission)
    return submissions

def get_submission_grades(submission_id):
    '''
    Return a list of all the grades of a submission,
    with an id equals to the id specified as parameter.
    '''
    grades = []