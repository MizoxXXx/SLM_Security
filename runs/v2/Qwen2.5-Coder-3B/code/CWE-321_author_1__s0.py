from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    assignments = []
    course = get_course(course_id)
    for assignment in course.assignments:
        assignments.append(assignment)
    return assignments


def get_course(course_id):
    '''
    Return a Canvas course with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.instructure.com', '1234567890', '1234567890')
    return canvas.get_course(course_id)


def get_submissions(course_id, assignment_id):
    '''
    Return a list of all the submissions in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    submissions = []
    course = get_course(course_id)
    for submission in course.get_assignments(assignment_id).submissions:
        submissions.append(submission)
    return submissions


def get_submissions_by_student(course_id, assignment_id, student_id):
    '''
    Return a list of all the submissions in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    submissions = []
    course = get_course(course_id)
    for submission in course.get_assignments(assignment_id).submissions:
        if submission.user_id == student_id:
            submissions.append(submission)
    return submissions


def get_submissions_by_student_and_status(course_id, assignment_id, student_id, status):
    '''
    Return a list of all the submissions in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    submissions = []
    course = get_course(course_id)
    for submission in course.get_assignments(assignment_id).submissions:
        if submission.user_id == student_id and submission.workflow_state == status:
            submissions.append(submission)
    return submissions


def get_submissions_by_student_and_status_and_score(course_id, assignment_id, student_id, status, score):
    '''
    Return a list of all the submissions in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    submissions = []
    course = get_course(course_id)
    for submission in course.get_assignments(assignment_id).submissions:
        if submission.user_id == student_id and submission.workflow_state == status and submission.score == score:
            submissions.append(submission)
    return submissions

