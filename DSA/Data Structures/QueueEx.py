# Define the Queue class
class Queue:
    # Constructor: initializes an empty list for the queue
    def __init__(self):
        self.queue = []  # Queue starts empty

    # Enqueue method: adds an item to the end of the queue
    def enqueue(self, item):
        self.queue.append(item)  # Add item to the end
        print(f"Enqueued {item} into the queue.")

    # Dequeue method: removes an item from the front of the queue
    def dequeue(self):
        if self.is_empty():  # Check if queue is empty
            print("Queue is empty. Cannot dequeue.")
            return None
        removed_item = self.queue.pop(0)  # Remove and return front item
        print(f"Dequeued {removed_item} from the queue.")
        return removed_item

    # Peek method: view the front item without removing it
    def peek(self):
        if self.is_empty():  # Check if queue is empty
            print("Queue is empty.")
            return None
        print(f"Front item is: {self.queue[0]}")
        return self.queue[0]

    # Check if queue is empty
    def is_empty(self):
        return len(self.queue) == 0  # Returns True if no items in queue

    # Display all items in the queue
    def display(self):
        if self.is_empty():
            print("Queue is empty.")
        else:
            print("Queue (front to rear):", self.queue)


# Create a Queue object
my_queue = Queue()

# Enqueue elements into the queue
my_queue.enqueue(10)  # Queue: [10]
my_queue.enqueue(20)  # Queue: [10, 20]
my_queue.enqueue(30)  # Queue: [10, 20, 30]

# Display queue
my_queue.display()  # Expected: 10 -> 20 -> 30

# Peek at the front item
my_queue.peek()  # Expected: 10

# Dequeue elements from the queue
my_queue.dequeue()  # Removes 10, Queue: [20, 30]
my_queue.dequeue()  # Removes 20, Queue: [30]

# Display queue again
my_queue.display()  # Expected: 30

# Dequeue remaining item
my_queue.dequeue()  # Removes 30, Queue is now empty

# Try dequeuing from an empty queue
my_queue.dequeue()  # Should show "_
