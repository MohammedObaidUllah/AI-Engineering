import copy
def calculate_averages(students):
    average_marks = {student["name"] : round(sum(student["marks"]) / len(student["marks"]), 2) for student in students if student["marks"]}

    return average_marks

def get_topper(students):
    average_marks = calculate_averages(students)
    if not average_marks:
        return None
    topper = max(average_marks, key=average_marks.get)
    return (topper, average_marks[topper])

def get_passed_students(students):
    average_marks = calculate_averages(students)
    return [name for name, marks in average_marks.items()  if marks >= 60]

def calculate_class_average(students):
    total_marks = sum(mark for student in students for mark in student["marks"])
    total_count = sum(len(student["marks"]) for student in students)
    if not total_count:
        return None
    class_average = round(total_marks / total_count, 2)
    return class_average

def create_backup(students):  
    return copy.deepcopy(students)


if __name__ == "__main__":
    students = [
        {"name": "Alice", "marks": [85, 90, 78]},
        {"name": "Bob", "marks": [65, 70, 72]},
        {"name": "Charlie", "marks": [95, 92, 88]},
        {"name": "David", "marks": [45, 55, 50]}
    ]
    assert calculate_averages(students) == {'Alice': 84.33, 'Bob': 69.0, 'Charlie': 91.67, 'David': 50.0}
    assert get_topper(students) == ("Charlie", 91.67)
    assert calculate_class_average(students) == 73.75
    assert get_passed_students(students) == ['Alice', 'Bob', 'Charlie']
    assert calculate_averages([]) == {}
    assert get_topper([]) is None
    assert get_passed_students([]) == []
    assert calculate_class_average([]) is None
    assert create_backup([]) == []
    dummy_1 = [
        {"name": "Alice", "marks": []},
        {"name": "Bob", "marks": []},
        {"name": "Charlie", "marks": []},
        {"name": "David", "marks": []}
    ]
    assert get_passed_students(dummy_1) == []
    assert calculate_averages(dummy_1) == {}
    assert get_topper(dummy_1) is None
    assert calculate_class_average(dummy_1) is None
    dummy_2 = [
        {"name": "Alice", "marks": [85, 90, 78, 54]},
        {"name": "Bob", "marks": [65, 70, 72, 62]},
        {"name": "Charlie", "marks": [95, 88]},
        {"name": "David", "marks": [45, 55, 50]}
    ]
    assert calculate_class_average(dummy_2) == 69.92
    dummy_3 = [
        {"name": "Alice", "marks": [95, 92, 88]},
        {"name": "Bob", "marks": [65, 70, 72]},
        {"name": "Charlie", "marks": [95, 92, 88]},
        {"name": "David", "marks": [45, 55, 50]}
    ]
    assert get_topper(dummy_3) == ('Alice', 91.67)
    dummy_4 = [
        {"name": "Alice", "marks": [95, 92, 88]},
        {"name": "Bob", "marks": [60, 60, 60]},
        {"name": "Charlie", "marks": [95, 92, 88]},
        {"name": "David", "marks": [45, 55, 50]}
    ]
    assert "Bob" in get_passed_students(dummy_4)
    backup = create_backup(students)
    students[0]["marks"].append(100)
    assert backup == [
        {"name": "Alice", "marks": [85, 90, 78]},
        {"name": "Bob", "marks": [65, 70, 72]},
        {"name": "Charlie", "marks": [95, 92, 88]},
        {"name": "David", "marks": [45, 55, 50]}
    ]
    print("All tests passed!")
