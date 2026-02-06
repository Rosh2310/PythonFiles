from collections import deque

jobs = deque(["Job1", "Job2", "Job3"])

while jobs:
    current_job = jobs.popleft()
    print(f"Processing {current_job}")
