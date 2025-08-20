class StudentNode:
    def __init__(self, roll, name, dept, cgpa):
        self.roll = roll
        self.name = name
        self.dept = dept
        self.cgpa = cgpa
        self.next = None


class StudentLinkedList:
    def __init__(self):
        self.head = None

    # Add a new student record (Insert at end)
    def add_student(self, roll, name, dept, cgpa):
        new_node = StudentNode(roll, name, dept, cgpa)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    # Delete a student by roll number
    def delete_student(self, roll):
        temp = self.head

        # if head itself is to be deleted
        if temp and temp.roll == roll:
            self.head = temp.next
            return True

        prev = None
        while temp and temp.roll != roll:
            prev = temp
            temp = temp.next

        if not temp:  # student not found
            return False

        prev.next = temp.next
        return True

    # Search for a student by roll number
    def search_student(self, roll):
        temp = self.head
        while temp:
            if temp.roll == roll:
                return temp
            temp = temp.next
        return None

    # Display all student records
    def display_students(self):
        temp = self.head
        if not temp:
            print("No records found.")
            return
        while temp:
            print(f"Roll: {temp.roll}, Name: {temp.name}, Dept: {temp.dept}, CGPA: {temp.cgpa}")
            temp = temp.next

if __name__ == "__main__":
    records = StudentLinkedList()

    # Adding 5 students
    records.add_student(44, "Pranav", "CSE", 8.9)
    records.add_student(56, "Divija", "Mech", 8.5)
    records.add_student(38, "Vishakan", "ME", 6.2)
    records.add_student(5, "Bala Girish", "CSE", 8.8)
    records.add_student(14, "Hariharan", "EEE", 9.3)

    print("\nAll Records:")
    records.display_students()

    roll_search = 38
    s = records.search_student(roll_search)
    print(f"\nSearching for Roll number {roll_search}:")
    
    if s:
        print(f"Found -> Roll: {s.roll}, Name: {s.name}, Dept: {s.dept}, CGPA: {s.cgpa}")
    else:
        print("Not found")

    roll_delete = 14
    print(f"\nDeleting Roll {roll_delete}:")
    if records.delete_student(roll_delete):
        print("Record Deleted Successfully.")
    else:
        print("Record Not Found.")

    print("\nAll Records after Deletion:")
    records.display_students()
