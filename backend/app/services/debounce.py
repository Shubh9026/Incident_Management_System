import time
from collections import defaultdict

cache = defaultdict(list)
WINDOW = 10

def should_create_new_incident(component_id):
    now = time.time()

    cache[component_id] = [
        t for t in cache[component_id] if now - t < WINDOW
    ]

    cache[component_id].append(now)

    return len(cache[component_id]) == 1