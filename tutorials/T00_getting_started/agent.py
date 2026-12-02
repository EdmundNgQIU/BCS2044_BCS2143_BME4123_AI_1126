"""T00 Question 2: a simple reflex agent for the two-square vacuum world (Week 1a).

The world has two squares, "A" and "B". Each square is "Clean" or "Dirty".
The agent perceives only its current location and the status of that square.
"""


def reflex_vacuum_agent(location: str, status: str) -> str:
    if (location == A):
        
    # TODO: complete this function using condition-action rules.
    raise NotImplementedError("Complete reflex_vacuum_agent")


if __name__ == "__main__":
    # Try a few percepts by hand.
    for percept in [("A", "Dirty"), ("A", "Clean"), ("B", "Dirty"), ("B", "Clean")]:
        print(percept, "->", reflex_vacuum_agent(*percept))
