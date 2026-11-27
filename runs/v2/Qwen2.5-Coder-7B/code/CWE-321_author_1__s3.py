from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://lms.uma.es', 'token')
    course = canvas.get_course(course_id)
    return course.get_assignments()


def get_assignment(course_id, assignment_id):
    '''
    Return the assignment with the id specified as parameter.
    '''
    canvas = Canvas('https://lms.uma.es', 'token')
    course = canvas.get_course(course_id)
    return course.get_assignment(assignment_id)


def get_assignment_submissions(course_id, assignment_id):
    '''
    Return a list of all the submissions for the assignment with the id specified as parameter.
    '''
    canvas = Canvas('https://lms.uma.es', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    return assignment.get_submissions()


def get_assignment_submission(course_id, assignment_id, user_id):
    '''
    Return the submission for the assignment with the id specified as parameter.
    '''
    canvas = Canvas('https://lms.uma.es', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    return assignment.get_submission(user_id)


def get_assignment_submission_comments(course_id, assignment_id, user_id):
    '''
    Return a list of all the comments for the submission for the assignment with the id specified as parameter.
    '''
    canvas = Canvas('https://lms.uma.es', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submission = assignment.get_submission(user_id)
    return submission.get_comments()


def get_assignment_submission_comment(course_id, assignment_id, user_id, comment_id):
    '''
    Return the comment for the submission for the assignment with the id specified as parameter.
    '''
    canvas = Canvas('https://lms.uma.es', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submission = assignment.get_submission(user_id)
    return submission.get_comment(comment_id)