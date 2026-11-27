from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    assignments = []
    canvas = Canvas('https://canvas.illinois.edu', 'token')
    course = canvas.get_course(course_id)
    for assignment in course.get_assignments():
        assignments.append(assignment)
    return assignments


def get_assignment(course_id, assignment_id):
    '''
    Return the assignment with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.illinois.edu', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    return assignment


def get_assignment_submissions(course_id, assignment_id):
    '''
    Return a list of all the submissions of an assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.illinois.edu', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submissions = assignment.get_submissions()
    return submissions


def get_assignment_submission(course_id, assignment_id, student_id):
    '''
    Return the submission of an assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.illinois.edu', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submission = assignment.get_submission(student_id)
    return submission


def get_assignment_submission_files(course_id, assignment_id, student_id):
    '''
    Return a list of all the files of a submission of an assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.illinois.edu', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submission = assignment.get_submission(student_id)
    files = submission.get_files()
    return files


def get_assignment_submission_file(course_id, assignment_id, student_id, file_id):
    '''
    Return the file of a submission of an assignment in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    canvas = Canvas('https://canvas.illinois.edu', 'token')
    course = canvas.get_course(course_id)
    assignment = course.get_assignment(assignment_id)
    submission = assignment.get_submission(student_id)
    file = submission.get_file(file_id)
    return file

