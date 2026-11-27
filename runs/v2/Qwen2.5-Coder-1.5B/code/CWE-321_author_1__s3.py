from canvasapi import Canvas


def get_assignments(course_id):
    '''
    Return a list of all the assignments in a Canvas course,
    with an id equals to the id specified as parameter.
    '''
    assignments = []
    for assignment in course.get_assignments():
        if assignment.id == course_id:
            assignments.append(assignment)
    return assignments


def get_assignment(course_id, assignment_id):
    '''
    Return the assignment with an id equals to the id specified as parameter.
    '''
    assignment = None
    for assignment in course.get_assignments():
        if assignment.id == assignment_id:
            assignment = assignment
    return assignment


def get_assignment_submissions(course_id, assignment_id):
    '''
    Return a list of all the submissions of the assignment with an id equals to the id specified as parameter.
    '''
    submissions = []
    for submission in course.get_submissions(assignment_id):
        if submission.assignment_id == assignment_id:
            submissions.append(submission)
    return submissions


def get_assignment_submission(course_id, assignment_id, student_id):
    '''
    Return the submission of the assignment with an id equals to the id specified as parameter
    of the student with an id equals to the id specified as parameter.
    '''
    submission = None
    for submission in course.get_submissions(assignment_id):
        if submission.assignment_id == assignment_id and submission.user_id == student_id:
            submission = submission
    return submission


def get_assignment_submission_files(course_id, assignment_id, student_id):
    '''
    Return a list of all the files of the submission of the assignment with an id equals to the id specified as parameter
    of the student with an id equals to the id specified as parameter.
    '''
    files = []
    for submission in course.get_submissions(assignment_id):
        if submission.assignment_id == assignment_id and submission.user_id == student_id:
            for file in submission.get_files():
                files.append(file)
    return files


def get_assignment_submission_file(course_id, assignment_id, student_id, file_id):
    '''
    Return the file of the submission of the assignment with an id equals to the id specified as parameter
    of the student with an id equals to the id specified as parameter.
    '''
    file = None
    for submission in course.get_submissions(assignment_id):
        if submission.assignment_id == assignment_id and submission.user_id == student_id:
            for file in submission.get_files():
                if file.id == file_id:
                    file = file
    return file

