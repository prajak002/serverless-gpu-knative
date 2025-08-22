# Workflow/Prompt-Chaining Engine Stub

class WorkflowEngine:
    def __init__(self):
        self.steps = []

    def add_step(self, func):
        self.steps.append(func)

    def run(self, input_data):
        data = input_data
        for step in self.steps:
            data = step(data)
        return data

# Example usage:
# engine = WorkflowEngine()
# engine.add_step(lambda x: x + " step1")
# engine.add_step(lambda x: x + " step2")
# print(engine.run("start"))
