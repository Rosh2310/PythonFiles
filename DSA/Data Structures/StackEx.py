# Define the Stack class
class Stack:
    # Constructor: initializes an empty list for the stack
    def __init__(self):
        self.stack = []  # Stack starts empty

    # Push method: adds an item to the top of the stack
    def push(self, item):
        self.stack.append(item)  # Add item at the end of the list
        print(f"Pushed {item} onto the stack.")

    # Pop method: removes the item from the top of the stack
    def pop(self):
        if self.is_empty():  # Check if stack is empty
            print("Stack is empty. Cannot pop.")
            return None
        removed_item = self.stack.pop()  # Remove and return top item
        print(f"Popped {removed_item} from the stack.")
        return removed_item

    # Peek method: shows the top item without removing it
    def peek(self):
        if self.is_empty():  # Check if stack is empty
            print("Stack is empty.")
            return None
        print(f"Top item is: {self.stack[-1]}")
        return self.stack[-1]

    # Check if stack is empty
    def is_empty(self):
        return len(self.stack) == 0  # Returns True if no items in stack

    # Display all items in the stack
    def display(self):
        if self.is_empty():
            print("Stack is empty.")
        else:
            print("Stack (top to bottom):", self.stack[::-1])  # Print from top


# Create a Stack object
my_stack = Stack()

# Push elements onto the stack
my_stack.push(10)  # Stack: [10]
my_stack.push(20)  # Stack: [10, 20]
my_stack.push(30)  # Stack: [10, 20, 30]

# Display stack
my_stack.display()  # Expected: 30 -> 20 -> 10

# Peek at the top item
my_stack.peek()  # Expected: 30

# Pop elements from the stack
my_stack.pop()  # Removes 30, Stack: [10, 20]
my_stack.pop()  # Removes 20, Stack: [10]

# Display stack again
my_stack.display()  # Expected: 10

# Pop remaining item
my_stack.pop()  # Removes 10, Stack is now empty

# Try popping from an empty stack
my_stack.pop()  # Should show "Stack is empty. Cannot pop."
