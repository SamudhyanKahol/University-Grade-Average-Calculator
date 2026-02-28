def total_credits(modules):
    total_credits = 0
    for row in modules:
        if row[3] == 0:
            continue
        total_credits += row[2]
    return total_credits

def grade_average(modules):
    total = total_credits(modules)
    grade_avg = 0
    for row in modules:
        module_credit = row[2]
        module_score = row[3]
        weight = (module_credit / total) * module_score
        grade_avg += weight
    return grade_avg

def predicted_credits(modules):
    pred = 0
    for row in modules:
        if row[4] == 1:
            pred += row[2]
    return pred

def credits_so_far(modules):
    cred = 0
    for row in modules:
        if row[4] == 0:
            cred += row[2]
    return cred

def grade_avg_prediction(modules):
    # this works out the grade avg for the predictions
    total = predicted_credits(modules)
    grade_avg = 0
    for row in modules:
        if row[4] == 1:
            module_credit = row[2]
            module_score = row[3]
            weight = (module_credit / total) * module_score
            grade_avg += weight
    return grade_avg

def grade_avg_so_far(modules):
    # this works out the grade avg for the scores that have been entered so far
    total = credits_so_far(modules)
    grade_avg = 0
    for row in modules:
        if row[4] == 0:
            module_credit = row[2]
            module_score = row[3]
            weight = (module_credit / total) * module_score
            grade_avg += weight
    return grade_avg