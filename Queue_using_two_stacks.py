class Queue:
    def __init__(self):
        self.s1 = []
        self.s2 = []

    def enqueue(self, x):
        self.s1.append(x)
        print("Inserted:", x)

    def dequeue(self):
        if not self.s1 and not self.s2:
            print("Queue is empty")
            return

        if not self.s2:
            while self.s1:
                self.s2.append(self.s1.pop())

        print("Removed:", self.s2.pop())

    def display(self):
        if not self.s1 and not self.s2:
            print("Queue is empty")
        else:
            queue = self.s2[::-1] + self.s1
            print("Queue elements:", queue)


q = Queue()

while True:
    print("\n1.Enqueue 2.Dequeue 3.Display 4.Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        val = int(input("Enter value: "))
        q.enqueue(val)

    elif choice == 2:
        q.dequeue()

    elif choice == 3:
        q.display()

    elif choice == 4:
        print("Program ended")
        break

    else:
        print("Invalid choice")
