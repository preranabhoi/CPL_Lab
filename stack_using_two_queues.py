from queue import Queue

class Stack:
    def __init__(self):
        self.q1 = Queue()
        self.q2 = Queue()

    def push(self, x):
        self.q2.put(x)

        while not self.q1.empty():
            self.q2.put(self.q1.get())

        self.q1, self.q2 = self.q2, self.q1
        print("Pushed:", x)

    def pop(self):
        if self.q1.empty():
            print("Stack is empty")
        else:
            print("Popped:", self.q1.get())

    def top(self):
        if self.q1.empty():
            print("Stack is empty")
        else:
            print("Top element:", self.q1.queue[0])


s = Stack()

while True:
    print("\n1.Push 2.Pop 3.Top 4.Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        value = int(input("Enter value to push: "))
        s.push(value)

    elif choice == 2:
        s.pop()

    elif choice == 3:
        s.top()

    elif choice == 4:
        print("Exiting program")
        break

    else:
        print("Invalid choice")
