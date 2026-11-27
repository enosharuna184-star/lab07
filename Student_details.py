import sys

def student_details(name, usn, college, city):

    return f"Name: {name}\nUSN: {usn}\nCollege: {college}\nCity: {city}"


if __name__ == "__main__":

    name = sys.argv[1]
    usn = sys.argv[2]
    college = sys.argv[3]
    city = sys.argv[4]

    print("\nStudent Details")
    print("----------------")

    print(student_details(name, usn, college, city))