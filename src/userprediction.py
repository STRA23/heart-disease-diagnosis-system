def user_predict():

    score = 0

    age = int(input("Enter Age: "))
    chol = int(input("Enter Cholesterol: "))
    trestbps = int(input("Enter Blood Pressure: "))
    thalch = int(input("Enter Maximum Heart Rate: "))

    exang = input("Exercise Induced Angina (True/False): ")
    oldpeak = float(input("Enter Oldpeak: "))
    cp = input("Chest Pain Type (asymptomatic/other): ")
    sex = input("Gender (Male/Female): ")
    ca = int(input("Enter Number of Major Vessels: "))
    thal = input("Thal (reversable defect/other): ")

    # Rule 1
    if age > 55:
        score += 1

    # Rule 2
    if chol > 240:
        score += 1

    # Rule 3
    if trestbps > 140:
        score += 1

    # Rule 4
    if thalch < 140:
        score += 1

    # Rule 5
    if exang.lower() == "true":
        score += 1

    # Rule 6
    if oldpeak > 2:
        score += 1

    # Rule 7
    if cp.lower() == "asymptomatic":
        score += 1

    # Rule 8
    if sex.lower() == "male":
        score += 1

    # Rule 9
    if ca >= 2:
        score += 1

    # Rule 10
    if thal.lower() == "reversable defect":
        score += 1

    print("\nRisk Score:", score)

    if score >= 4:
        print("Prediction: Heart Disease Detected")
    else:
        print("Prediction: No Heart Disease")


user_predict()