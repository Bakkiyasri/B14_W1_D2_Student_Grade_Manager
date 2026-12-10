# Student Grade Manager - Stores student marks, calculates grades, and displays a formatted summary report

## Function: get_valid_name() -> str:

This function gets the **Name** as input and returns the string 
While loop for getting user input breaks when the below condition fails.

**Condition:**
1. Doesnot accept Empty string
2. Feature is added to accept only the letters and spaces

`char.isalpha() — True for letters (A–Z, a–z, and Unicode letters)`
`char.isspace() — True for spaces between words (such as "Priya Nair")`

#### Code:
`if not all(char.isalpha() or char.isspace() for char in name):`
            `print("Invalid input: Use letters and spaces only (no numbers or special characters).")`



## Function: get_valid_mark() -> float:

This function gets the **Mark** as input and returns the mark in float
While loop for getting user input breaks when the below condition fails.

**Condition:**
1. checks for Empty
2. accept only numbers, float
3. check the marks range is between 0 and 100



## Function: get_grade((mark: float) -> str: 
this function is used to determine the grade based on marks. the marks is passed as argument



## Function: add_student(students: list[dict])

to add the name, mark and grade as list and the values are stored in dictionary format and print the details


## Function: show_results(students: list[dict]) -> None:

***Condition**
show the added student records in table.
throws error when there is no record added

***Feature**
1. Dynamic name column width so long names don't break alignment

* Compares the word "Name" and students_name in length for finding the maximum value in Loop
 `name_width = max(len("Name"), max(len(s["name"]) for s in students)) + 2`


# Function main()
Displays the heading" "Student Grade manager" and gives 3 options to choose to add a student, show student and exit


`if __name__ == "__main__":`
    `main()`

__name__ — A built-in special variable Python sets automatically for every file.

When you run grade_manager.py directly, Python sets __name__ to "__main__".

When another script writes import grade_manager, Python sets grade_manager.__name__ to "grade_manager".

if __name__ == "__main__": — Checks whether the file is the main program being started right now.