from collections import deque
printer_queue = deque()

# Add print jobs
printer_queue.append("Document1.pdf")
printer_queue.append("Document2.docx")
printer_queue.append("Image1.png")

# Process print jobs
while printer_queue:
    job = printer_queue.popleft()
    print(f"Printing: {job}")
