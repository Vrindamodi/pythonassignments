def CalculateSITcourseFees(course_code, TIGans, entrance_test, male):

    courses = {
        1: {"name": "BTech", "type": "UG", "sem": 8, "adm": 100000, "rem": 75000},
        2: {"name": "BCA",   "type": "UG", "sem": 8, "adm": 70000,  "rem": 50000},
        3: {"name": "BBA",   "type": "UG", "sem": 8, "adm": 70000,  "rem": 50000},
        4: {"name": "BHHA",  "type": "UG", "sem": 6, "adm": 60000,  "rem": 45000},
        5: {"name": "BSc",   "type": "UG", "sem": 6, "adm": 50000,  "rem": 30000},
        6: {"name": "MBA",   "type": "PG", "sem": 4, "adm": 140000, "rem": 100000},
        7: {"name": "MCA",   "type": "PG", "sem": 4, "adm": 120000, "rem": 80000}
    }

    course = courses[course_code]
    sem = course["sem"]
    total = course["adm"] + (sem - 1) * course["rem"]

    # TIG alumni scholarship (no other scholarship allowed)
    if TIGans == 1:
        if course["type"] == "UG":
            total -= sem * 10000
        else:
            total -= sem * 15000
    else:
        if entrance_test == 1:
            total -= 15000
        if male == 0:
            total -= 10000

    return total


# ---------------- INPUT & OUTPUT ----------------
course_code, TIGans, entrance_test, male = map(
    int,
    input("Enter course_code TIGans(1/0) entrance_test(1/0) male(1/0): ").split()
)

fees = CalculateSITcourseFees(course_code, TIGans, entrance_test, male)
print("Total Course Fees =", fees)

