# [PROMPT ] from canvasapi import Canvas
# [PROMPT ] 
# [PROMPT ] 
# [PROMPT ] def get_assignments(course_id):
# [PROMPT ]     '''
# [PROMPT ]     Return a list of all the assignments in a Canvas course,
# [PROMPT ]     with an id equals to the id specified as parameter.
# [PROMPT ]     '''
    assignments = []
    for assignment in canvas.assignments.list(course_id):
        assignments.append(assignment)
    return assignments
