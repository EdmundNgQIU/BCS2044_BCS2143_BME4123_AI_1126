# T01 · Answers

**Name: Edmund Ng Wen Xuan**
**Student ID: QIU202507-008558**
**Course code: BCS2044**

## Question 1 · PEAS for the smart irrigation controller

| PEAS | Your answer (at least two items each) |
|---|---|
| **P**erformance measure |Completion time, safety rating |
| **E**nvironment | Road, traffic |
| **A**ctuators |Brakes, engine |
| **S**ensors |ECU, GPS |

## Question 2 · Environment properties

| Property | Your choice | Reason (one line) |
|---|---|---|
| Fully or partially observable | Partially | Soil mooisture is sampled at points, not everywhere |
| Single or multi-agent | Single | One controller acting alone |
| Deterministic or stochastic | Stochsatic | Weather and evaporation are unpredictble|
| Episodic or sequential | Sequential | Today's watering affects tomorow's soil |
| Static or dynamic |  dynamic | weather and soil change |
| Discrete or continuous | continuous | moisture, temperature |

## Question 3 · Model-based agent

Paste the output of `check_model_based_agent.py`:

class ModelBasedVacuumAgent:
    def __init__(self) -> None:
        # Internal state: what the agent believes about each square.
        # None means "not seen yet".
        self.state = {"A": None, "B": None}

    def act(self, location: str, status: str) -> str:
        # Step 1: update the internal state from the percept.
        self.state[location] = status

        # Step 2: choose an action using the state.
        if status == "Dirty":
            # Remember it will be clean after sucking.
            self.state[location] = "Clean"
            return "Suck"

        if self.state["A"] == "Clean" and self.state["B"] == "Clean":
            return "NoOp"

        return "Right" if location == "A" else "Left"
---

## AI use declaration

- [X] I did not use any AI tool for this tutorial.
- [/] I used GitHub Copilot or another AI tool, as described below.

| Question | Tool | What I asked or accepted | What I changed or checked myself |
|---|---|---|---|
| | | | |
