def predict(row):

    score = 0

    # Rule 1
    if row['age'] > 55:
        score += 1

    # Rule 2
    if row['chol'] > 240:
        score += 1

    # Rule 3
    if row['trestbps'] > 140:
        score += 1

    # Rule 4
    if row['thalch'] < 140:
        score += 1

    # Rule 5
    if row['exang'] == True:
        score += 1

    # Rule 6
    if row['oldpeak'] > 2:
        score += 1

    # Rule 7
    if row['cp'] == 'asymptomatic':
        score += 1

    # Rule 8
    if row['sex'] == 'Male':
        score += 1

    # Rule 9
    if row['ca'] >= 2:
        score += 1

    # Rule 10
    if row['thal'] == 'reversable defect':
        score += 1

    if score >= 4:
        return 1
    else:
        return 0