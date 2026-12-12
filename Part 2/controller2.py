#AI used in the creation of try/except blocks
from pathlib import Path

from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QMessageBox

from model2 import GradesModel

#Main class that holds the window and controls for that
class MainWindow(QMainWindow):
    #Initializes the ui file and connects the buttons
    def __init__(self) -> None:
        super().__init__()
        ui_file = Path(__file__).with_name("Part 2 design.ui")
        uic.loadUi(str(ui_file), self)
        self.setFixedSize(self.size())

        self.__model = GradesModel()
        self.pushButton_5.clicked.connect(self.add_grade)
        self.pushButton_6.clicked.connect(self.show_final_grade)
        self.pushButton_7.clicked.connect(self.reset_grades)
        self.textEdit.returnPressed.connect(self.add_grade)
        self.update_display()

    #Updates the display from the function where it finds the values of max, min, and average of the file
    def update_display(self) -> None:
        self.ValueList.setPlainText("\n".join(self.__model.format_grade(grade) for grade in self.__model.get_grades()))

        summary = self.__model.summary()
        if summary is None:
            highest = lowest = average = "N/A"
        else:
            highest, lowest, average = (self.__model.format_grade(grade) for grade in summary)

        self.highestGradeValue.setText(highest)
        self.lowestGradeValue.setText(lowest)
        self.averageGradeValue.setText(average)

    #GUI visuals for adding a grade, shows a status bar at the bottom of the window when added
    def add_grade(self) -> None:
        try:
            self.__model.add_grade(self.textEdit.text().strip())
        except ValueError as error:
            QMessageBox.warning(self, "Invalid grade", str(error))
            return
        except OSError as error:
            QMessageBox.critical(self, f"Unable to save grade. Could not save grade: {error}")
            return

        self.textEdit.clear()
        self.update_display()
        self.statusbar.showMessage("Grade added.", 3000)

    #Utilizes the reset grades button and asks a check to make sure it wasn't a misclick
    def reset_grades(self) -> None:
        answer = QMessageBox.question(self, "Reset grades", "Are you sure?", QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No)
        if answer != QMessageBox.StandardButton.Yes:
            return

        try:
            self.__model.reset_grades()
        except OSError as error:
            QMessageBox.critical(self, f"Unable to reset grades. Could not clear grades: {error}")
            return

        self.update_display()
        self.label_7.clear()
        self.statusbar.showMessage("Grade list reset.", 3000)

    #Gives the final grade as a letter grade using the rubric
    def show_final_grade(self) -> None:
        try:
            letter_grade = self.__model.letter_grade(self.textEdit_2.text().strip())
        except ValueError as error:
            QMessageBox.warning(self, "Unable to calculate grade", str(error))
            return

        self.label_7.setText(letter_grade)
