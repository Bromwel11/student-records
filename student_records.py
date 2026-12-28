import json

FILE_NAME = "Students.json"
student_records = {}

def load_records():
  try:
    with open(FILE_NAME) as file:
      data = json.load(file)
  except FileNotFoundError:
    return
  for name, details in data.items():
    details["courses"] = set(details["courses"])
    student_records[name] = details

def save_records():
  data = {}
  for name, details in student_records.items():
    data[name] = {
      "age": details["age"],
      "grades": details["grades"],
      "courses": list(details["courses"])
    }
  with open(FILE_NAME, "w") as file:
    json.dump(data, file)

def add_student(name, age, courses):
  if name in student_records:
    print(f"Student '{name}' already exists.")
    return
  student_records[name] = {"age": age, "grades": [], "courses": set(courses)}
  save_records()
  print(f"Student '{name}' added successfully.")

def add_grade(name, grade):
  if name not in student_records:
    print(f"Student '{name}' not found.")
    return
  student_records[name]["grades"].append(grade)
  save_records()
  print(f"Grade {grade} added for student '{name}'.")

def is_enrolled(name, course):
  if name not in student_records:
    print(f"Student '{name}' not found.")
    return False
  return course in student_records[name]["courses"]

def calculate_average_grade(name):
  if name not in student_records:
    print(f"Student '{name}' not found.")
    return None
  grades = student_records[name]["grades"]
  if not grades:
    return 0
  return sum(grades) / len(grades)

def show_students():
  if not student_records:
    print("No students yet.")
    return
  for name, details in student_records.items():
    courses = ",".join(sorted(details["courses"]))
    average = calculate_average_grade(name)
    print(f"{name} | Age: {details['age']} | Courses: {courses} | Average: {average:.1f}")
    
def list_students_by_course(course):
  return [name for name,details in student_records.items()
          if course in details["courses"]]

def filter_top_students(threshold):
  return [name for name in student_records
          if calculate_average_grade(name) > threshold]

def ask_number(question):
  while True:
    answer = input(question)
    if answer.isdigit() and int(answer) <= 100:
      return int(answer)
    print("Enter a whole number from 0 to 100.")


def main():
  load_records()
  while True:
    print("\n1. Add student")
    print("2. Add grade")
    print("3. Show all students")
    print("4. Find students by course")
    print("5. Show top students")
    print("6. Check enrollment")
    print("7. Exit")
    choice = input("Choose 1-7: ")
    
    if choice == "1":
      name = input("Name: ").strip().title()
      age = ask_number("Age: ")
      courses = input("Courses: ").split(",")
      add_student(name, age, [c.strip().title() for c in courses if c.strip()])
    elif choice == "2":
      name = input("Name: ").strip().title()
      add_grade(name, ask_number("Grade: "))
    elif choice == "3":
      show_students()
    elif choice == "4":
      course = input("Course: ").strip().title()
      print(list_students_by_course(course))
    elif choice == "5":
      print(filter_top_students(ask_number("Above which average? ")))
    elif choice == "6":
      name = input("Name: ").strip().title()
      course = input("Course: ").strip().title()
      print(is_enrolled(name, course))
    elif choice == "7":
      break
    else:
      print("Invalid choice.")

if __name__== "__main__":
  main()
                        
