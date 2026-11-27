from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    assignments = []
    course = Canvas.get_course(course_id)
    for assignment in course.get_assignments():
        assignments.append(assignment)
    return assignments


def get_assignment(course_id, assignment_id):
    '''
    Return the assignment with the id specified as parameter.
    '''
    course = Canvas.get_course(course_id)
    return course.get_assignment(assignment_id)


def get_submission(assignment_id, student_id):
    '''
    Return the submission of the student with the id specified as parameter
    to the assignment with the id specified as parameter.
    '''
    assignment = Canvas.get_assignment(assignment_id)
    return assignment.get_submission(student_id)


def get_submissions(assignment_id):
    '''
    Return a list of all the submissions to the assignment with the id specified as parameter.
    '''
    assignment = Canvas.get_assignment(assignment_id)
    submissions = []
    for submission in assignment.get_submissions():
        submissions.append(submission)
    return submissions


def get_submissions_by_student(assignment_id, student_id):
    '''
    Return the submission of the student with the id specified as parameter
    to the assignment with the id specified as parameter.
    '''
    assignment = Canvas.get_assignment(assignment_id)
    return assignment.get_submission(student_id)


def get_submissions_by_students(assignment_id):
    '''
    Return a list of all the submissions to the assignment with the id specified as parameter.
    '''
    assignment = Canvas.get_assignment(assignment_id)
    submissions = []
    for submission in assignment.get_submissions():
        submissions.append(submission)
    return submissions


def get_submissions_by_student_by_group(assignment_id, student_id, group_id):
    '''
    Return the submission of the student with the id specified as parameter
    to the assignment with the id specified as parameter.
    '''
    assignment = Canvas.get_assignment(assignment_id)
    return assignment.get_submission(student_id, group_id)


def get_submissions_by_students_by_group(assignment_id):
    '''
    Return a list of all the submissions to the assignment with the id specified as parameter.
    '''
    assignment = Canvas.get_assignment(assignment_id)
    submissions = []
    for submission in assignment.get_submissions():
        submissions.append(submission)
    return submissions


def get_submissions_by_student_by_group_by_section(assignment_id, student_id, group_id, section_id):
    '''
    Return the submission of the student with the id specified as parameter
    to the assignment with the id specified as parameter.
    '''
    assignment = Canvas.get