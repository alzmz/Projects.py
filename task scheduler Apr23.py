from datetime import datetime

# Lists to store data
meetings = []
tasks = []
availability = []

# Main menu
def main_menu():
    while True:
        print("\nTask Scheduler for Office Management")
        print("1. Schedule meetings")
        print("2. Manage project deadlines")
        print("3. Track employee availability")
        print("0. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            meeting_menu()
        elif choice == "2":
            deadline_menu()
        elif choice == "3":
            employee_menu()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid input. Try again.")

# Meeting scheduler menu
def meeting_menu():
    while True:
        print("\nMeeting scheduler")
        print("1. Add meeting")
        print("2. View meetings")
        print("3. Delete meeting")
        print("4. Back to main menu")
        choice = input("Choose an option: ")
        if choice == "1":
            add_meeting()
        elif choice == "2":
            view_meetings()
        elif choice == "3":
            delete_meeting()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")

# Conflict check
def check_conflict(date, time):
    for meeting in meetings:
        parts = meeting.split("|")
        if parts[0] == date and parts[1] == time:
            return True
    return False

# Add meeting
def add_meeting():
    date = input("Enter date (YYYY-MM-DD): ")
    time = input("Enter time (HH:MM): ")
    participants = input("Enter participant names: ")
    if check_conflict(date, time):
        print("Conflict! There's already a meeting at that time.")
    else:
        meetings.append(date + "|" + time + "|" + participants)
        print("Meeting added.")

# View meetings
def view_meetings():
    print("\nScheduled meetings:")
    if not meetings:
        print("No meetings scheduled.")
    for m in meetings:
        print("-", m)

# Delete meeting
def delete_meeting():
    view_meetings()
    date_to_delete = input("Enter meeting date to delete (YYYY-MM-DD): ")
    found = False
    for meeting in meetings:
        parts = meeting.split("|")
        if parts[0] == date_to_delete:
            meetings.remove(meeting)
            print("Meeting deleted:", meeting)
            found = True
      
# Project deadlines
def calculate_days_left(due_date):
    today = datetime.today()
    due = datetime.strptime(due_date, "%Y-%m-%d")
    return (due - today).days

def add_task():
    task_name = input("Enter task name: ")
    deadline = input("Enter deadline (YYYY-MM-DD): ")
    tasks.append(task_name + "|" + deadline)
    print("Task added.")

def view_tasks():
    print("\nTasks:")
    today = datetime.now().date()
    for task in tasks:
        parts = task.split("|")
        name = parts[0]
        due = parts[1]
        due_date = datetime.strptime(due, "%Y-%m-%d").date()
        days_left = (due_date - today).days
        print(f"- {name}: {days_left} days left (Due: {due})")

def show_tasks_by_urgency():
    print("\nTasks by urgency:")
    task_list = []
    for task in tasks:
        parts = task.split("|")
        name = parts[0]
        due = parts[1]
        days_left = calculate_days_left(due)
        task_list.append(str(days_left) + "|" + name + "|" + due)

    # Sort manually

def deadline_menu():
    while True:
        print("\nProject deadlines")
        print("1. Add task")
        print("2. View tasks")
        print("3. Sort tasks by urgency")
        print("4. Back to main menu")
        choice = input("Choose option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            show_tasks_by_urgency()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")

# Employee availability
def update_availability():
    name = input("Enter employee name: ")
    new_slot = input("Enter availability slot ")
    found = False


def find_available():
    time_slot = input("Enter time slot: ")
    print("\nAvailable employees:")
    found = False
    for entry in availability:
        name, slot = entry.split("|")
        if time_slot in slot:
            print("-",name)
            found = True
    if not found:
        print("No employee available.")

def employee_menu():
    while True:
        print("\n Employee availability")
        print("1. Add/Update availability")
        print("2. Check who's available")
        print("3. Back to main menu")
        choice = input("Choose an option: ")

        if choice == "1":
            update_availability()
        elif choice == "2":
            find_available()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")

# Start the program
main_menu()