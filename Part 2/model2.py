#AI used for try/except blocks
import math
from pathlib import Path

#Class that contains all the information for how the grading works and grabbing grades
class GradesModel:
    #Private grade file
    __GRADES_FILE = Path(__file__).with_name("grades.txt")

    #Initial function which uses the load grades function to get the file if it exists
    def __init__(self) -> None:
        self.__grades = self.__load_grades()


    #Returns the list of grades
    def get_grades(self) -> list[float]:
        return list(self.__grades)

    #Function used to check to make sure value entered is a float value and not negative or infinite
    def check_grade(self, value: str) -> float:
        try:
            grade = float(value)
        except ValueError as error:
            raise ValueError("Enter a numeric grade.") from error

        if not math.isfinite(grade) or grade < 0:
            raise ValueError("Enter a valid grade of zero or higher.")
        return grade

    #Function that contains how the grade is formatted, if it is an integer, it is displayed as such. If it's a float number, it has 2 float values
    def format_grade(self, grade: float) -> str:
        return str(int(grade)) if grade.is_integer() else f"{grade:.2f}"

    #Loads the grades from the file if it exists
    def __load_grades(self) -> list[float]:
        try:
            grade_file = self.__GRADES_FILE.open("r", encoding="utf-8")
        except FileNotFoundError:
            return []

        grades = []
        with grade_file:
            for line_number, line in enumerate(grade_file, start=1):
                try:
                    grades.append(self.check_grade(line.strip()))
                except ValueError as error:
                    raise ValueError(f"Invalid grade on line {line_number} of {self.__GRADES_FILE.name}: {error}") from error
        return grades

    #Adds a grade to the file and list
    def add_grade(self, value: str) -> float:
        grade = self.check_grade(value)
        with self.__GRADES_FILE.open("a") as grade_file:
            grade_file.write(f"{self.format_grade(grade)}\n")
        self.__grades.append(grade)
        return grade

    #Resets all grades in the file and list by deleting it
    def reset_grades(self) -> None:
        self.__GRADES_FILE.write_text("")
        self.__grades.clear()

    #Shows the data of the list and adjusts on the GUI in real time. Maximum val, Minimum val, and the average get shown
    def summary(self) -> list[float, float, float] | None:
        if not self.__grades:
            return None
        return (
            max(self.__grades),
            min(self.__grades),
            sum(self.__grades) / len(self.__grades)
            )

    #Rules for how the grading is in terms of the "Find your grade" area
    def letter_grade(self, value: str) -> str:
        if not self.__grades:
            raise ValueError("Add grades to the list first.")

        grade = self.check_grade(value)
        difference = max(self.__grades) - grade
        if grade == 0 or difference >= 40:
            return "F"
        if difference >= 30:
            return "D"
        if difference >= 20:
            return "C"
        if difference >= 10:
            return "B"
        return "A"
