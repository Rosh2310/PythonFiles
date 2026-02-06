# Define a Node class to represent each element in the Linked List
class Node:
    def __init__(self, data):
        self.data = data      # Store the actual data (value)
        self.next = None      # Pointer to the next node (initially None)


# Define the LinkedList class to manage the list
class LinkedList:
    def __init__(self):
        self.head = None      # Start with an empty list; head points to nothing

    # Method to add a new node at the end of the list
    def append(self, data):
        new_node = Node(data)          # Create a new node with the given data

        # If the list is empty, make this new node the head
        if self.head is None:
            self.head = new_node
            return

        # Otherwise, traverse to the end of the list
        last_node = self.head
        while last_node.next:
            last_node = last_node.next  # Move to the next node

        last_node.next = new_node       # Link the last node to the new node

    # Method to display all elements in the list
    def display(self):
        current = self.head             # Start at the head of the list
        while current:
            print(current.data, end=" -> ")  # Print data followed by arrow
            current = current.next           # Move to the next node
        print("None")                        # Print None at the end


# Create a LinkedList object
my_list = LinkedList()

# Add elements to the linked list
my_list.append(10)    # Add 10
my_list.append(20)    # Add 20
my_list.append(30)    # Add 30
my_list.append(40)    # Add 40

# Display the Linked List
print("Linked List elements:")
my_list.display()


""" my_list = LinkedList()
[HEAD] → None
my_list.append(10)
[HEAD] → [10 | None]
my_list.append(20)
[20 | None]
[HEAD] → [10 | Next] → [20 | None]
my_list.append(30)
[30 | None]
[HEAD] → [10 | Next] → [20 | Next] → [30 | None]
my_list.append(40)
[HEAD] → [10 → 20 → 30 → 40 → None]
10 -> 20 -> 30 -> 40 -> None """