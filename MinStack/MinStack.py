class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val):
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)
        print(f"Pushed {val}")

    def pop(self):
        if not self.stack:
            print("Stack is empty!")
            return
        val = self.stack.pop()
        if val == self.min_stack[-1]:
            self.min_stack.pop()
        print(f"Popped {val}")

    def top(self):
        if not self.stack:
            print("Stack is empty!")
        else:
            print(f"Top element: {self.stack[-1]}")

    def get_min(self):
        if not self.min_stack:
            print("Stack is empty!")
        else:
            print(f"Minimum element: {self.min_stack[-1]}")

def menu():
    ms = MinStack()
    while True:
        print("\n--- MinStack Menu ---")
        print("1. Push\n2. Pop\n3. Top\n4. Get Minimum\n5. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            val = int(input("Enter value to push: "))
            ms.push(val)
        elif choice == "2":
            ms.pop()
        elif choice == "3":
            ms.top()
        elif choice == "4":
            ms.get_min()
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()
