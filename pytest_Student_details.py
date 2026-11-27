from Student_details import student_details

def test_student_name():
    result = student_details("Enosh", "01FE25BCA030", "KLE Technological University", "Hubli")
    assert "Name: Enosh" in result


def test_student_usn():
    result = student_details("Enosh", "01FE25BCA030", "KLE Technological University", "Hubli")
    assert "USN: 01FE25BCA030" in result


def test_student_college():
    result = student_details("Enosh", "01FE25BCA030", "KLE Technological University", "Hubli")
    assert "College: KLE Technological University" in result


def test_student_city():
    result = student_details("Enosh", "01FE25BCA030", "KLE Technological University", "Hubli")
    assert "City: Hubli" in result