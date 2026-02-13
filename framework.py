class Agent:
    def __init__(self, name, goal):
        self.name = name
        self.goal = goal

    def run(self, inputs):
        print(f"--- Meta-Agent Running Goal: {self.goal} ---")
        goal_node = self.build_graph()
        # Simple recursive runner simulation
        current = goal_node
        data = inputs
        while current and hasattr(current, 'connections'):
            if hasattr(current, 'action'):
                result = current.action(**data)
                data.update(result)
            if current.connections:
                current = current.connections[0]
            else:
                break
        return data

class Node:
    def __init__(self, name, description, input_keys, output_keys, action=None):
        self.name = name
        self.description = description
        self.input_keys = input_keys
        self.output_keys = output_keys
        self.action = action
        self.connections = []

    def connect_to(self, other_node):
        self.connections.append(other_node)

class GoalNode(Node):
    def __init__(self, description):
        super().__init__("Goal", description, [], [])
