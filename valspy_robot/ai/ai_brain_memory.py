# ai_brain_memory.py - simple in-memory memory store
memory = []

def remember(item):
    memory.append(item)

def recall(last_n=5):
    return memory[-last_n:]
