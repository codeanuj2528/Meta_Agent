from framework import Agent, Node, GoalNode

# Define the Meta-Agent
class MetaAgent(Agent):
    def __init__(self):
        super().__init__(name="Meta-Agent", goal="Triage GitHub issues and suggest fixes")

    def build_graph(self):
        # 1. Goal: Understand what the user/repo needs
        goal_node = GoalNode("Read latest issue and categorize it")
        
        # 2. Triage Node: Analyze the issue text
        def triage_logic(issue_text):
            print(f"--- Triaging: {issue_text} ---")
            if "error" in issue_text.lower() or "bug" in issue_text.lower():
                return {"category": "Bug", "severity": "High"}
            return {"category": "Feature Request", "severity": "Low"}

        triage_node = Node(
            name="triage_issue",
            description="Analyzes the issue text",
            input_keys=["issue_text"],
            output_keys=["category", "severity"],
            action=triage_logic
        )

        # 3. Researcher Node: Scan the codebase
        def research_logic(category):
            print(f"--- Researching: {category} ---")
            files = ["core/runtime.py", "framework/agent.py"] if category == "Bug" else ["docs/roadmap.md"]
            return {"relevant_files": files}

        researcher_node = Node(
            name="find_relevant_code",
            description="Finds relevant code",
            input_keys=["category"],
            output_keys=["relevant_files"],
            action=research_logic
        )

        # Connect them
        goal_node.connect_to(triage_node)
        triage_node.connect_to(researcher_node)

        return goal_node

if __name__ == "__main__":
    agent = MetaAgent()
    # Mocking a run
    sample_issue = "I found a connection error in the core runtime."
    result = agent.run({"issue_text": sample_issue})
    print(f"\nFINAL OUTPUT: {result}")
