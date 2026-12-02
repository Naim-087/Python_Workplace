import json

import pytest

from students.manage_student import find_student
from utils import calculations, file_handler


# Sample student records for testing
sample_students = [
    {"id": 1, "name": "Rahim", "age": 22, "marks": 80},
    {"id": 2, "name": "Karim", "age": 23, "marks": 90},
    {"id": 3, "name": "Nila", "age": 21, "marks": 70},
]


# --------------------------------
# 1. Test find_student()
# --------------------------------

def test_find_student_success():

    result = find_student(sample_students, 1)

    assert result == {
        "id": 1,
        "name": "Rahim",
        "age": 22,
        "marks": 80
    }


def test_find_student_not_found():

    result = find_student(sample_students, 100)

    assert result is None


# --------------------------------
# 2. Test calculate_average_marks()
# --------------------------------

def test_calculate_average_marks(monkeypatch, capsys):

    # Replace load_students() with sample data
    monkeypatch.setattr(
        calculations,
        "load_students",
        lambda: sample_students
    )

    result = calculations.calculate_average_marks()

    captured = capsys.readouterr()

    # (80 + 90 + 70) / 3 = 80
    assert "80" in captured.out
    assert result is None


def test_calculate_average_marks_empty(monkeypatch, capsys):

    monkeypatch.setattr(
        calculations,
        "load_students",
        lambda: []
    )

    result = calculations.calculate_average_marks()

    captured = capsys.readouterr()

    assert result is None
    assert "No student records available!" in captured.out


# --------------------------------
# 3. Test save_students()
# --------------------------------

def test_save_students(tmp_path, monkeypatch):

    # Use a temporary directory instead of the real data folder
    test_data_dir = tmp_path / "data"
    test_student_file = test_data_dir / "students.json"

    monkeypatch.setattr(file_handler, "DATA_DIR", test_data_dir)
    monkeypatch.setattr(file_handler, "STUDENT_FILE", test_student_file)

    result = file_handler.save_students(sample_students)

    assert result is True
    assert test_student_file.exists()

    # Check that saved JSON contains the correct data
    with open(test_student_file, "r") as file:
        saved_data = json.load(file)

    assert saved_data == sample_students


# --------------------------------
# 4. Test load_students()
# --------------------------------

def test_load_students(tmp_path, monkeypatch):

    test_data_dir = tmp_path / "data"
    test_student_file = test_data_dir / "students.json"

    monkeypatch.setattr(file_handler, "DATA_DIR", test_data_dir)
    monkeypatch.setattr(file_handler, "STUDENT_FILE", test_student_file)

    # Create test JSON data
    test_data_dir.mkdir(parents=True)

    with open(test_student_file, "w") as file:
        json.dump(sample_students, file)

    result = file_handler.load_students()

    assert result == sample_students


def test_load_students_when_file_does_not_exist(tmp_path, monkeypatch):

    test_data_dir = tmp_path / "data"
    test_student_file = test_data_dir / "students.json"

    monkeypatch.setattr(file_handler, "DATA_DIR", test_data_dir)
    monkeypatch.setattr(file_handler, "STUDENT_FILE", test_student_file)

    result = file_handler.load_students()

    assert result == []
    assert test_student_file.exists()