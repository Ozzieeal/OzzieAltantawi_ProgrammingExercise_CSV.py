# OzzieAltantawi_ProgrammingExercise_CSV.py
# This program allows an instructor to enter student names and exam grades,
# saves them in a CSV file, and then reads and displays the data in a table.

import csv

# Function to write student records into grades.csv
def write_grades():
    print("Welcome to the Grade Entry Program.\n")
    num_students = int(input("How many students do you want to enter? "))

    # Open the file for writing with header
    with open('grades.csv', mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["First Name", "Last Name", "Exam 1", "Exam 2", "Exam 3"])

        # Loop for each student
        for i in range(num_students):
            print(f"\nEntering data for student {i + 1}:")
            first_name = input("Enter first name: ")
            last_name = input("Enter last name: ")
            exam1 = int(input("Enter Exam 1 grade: "))
            exam2 = int(input("Enter Exam 2 grade: "))
            exam3 = int(input("Enter Exam 3 grade: "))

            writer.writerow([first_name, last_name, exam1, exam2, exam3])
    print("\nGrades successfully saved to grades.csv!\n")

# Function to read and display grades from the CSV file
def read_grades():
    print("--- Student Grades Table ---\n")

    # Open the file for reading
    with open('grades.csv', mode='r') as file:
        reader = csv.reader(file)
        for row in reader:
            print("{:<12} {:<12} {:<8} {:<8} {:<8}".format(*row))

# Main function
def main():
    write_grades()
    read_grades()

if __name__ == "__main__":
    main()
