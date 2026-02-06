undo_stack = []  # Stack to store actions for undo
redo_stack = []  # Stack to store actions for redo

def perform_action(action):
    undo_stack.append(action)  # Add action to undo history
    redo_stack.clear()         # Clear redo history (new action resets redo stack)
    print(f"Performed: {action}")

def undo():
    if undo_stack:  # Check if there's anything to undo
        action = undo_stack.pop()  # Remove last action from undo stack
        redo_stack.append(action)  # Push it onto redo stack
        print(f"Undo: {action}")
    else:
        print("Nothing to undo.")

def redo():
    if redo_stack:  # Check if there's anything to redo
        action = redo_stack.pop()  # Remove last undone action from redo stack
        undo_stack.append(action)  # Push it back onto undo stack
        print(f"Redo: {action}")
    else:
        print("Nothing to redo.")

# Example usage
perform_action("Type A")  # Perform first action
perform_action("Type B")  # Perform second action
undo()                    # Undo last action ("Type B")
redo()                    # Redo last undone action ("Type B")
