# Meta-Agent Configuration & Instructions

This agent is designed to help maintain the Aden Hive repository by automatically triaging issues.

## How to Run
1. Ensure your `venv` is activated.
2. Run the agent:
   ```bash
   python agent.py
   ```
3. (Optional) Run with Hive TUI:
   ```bash
   hive run . --tui
   ```

## Next Tasks
- [ ] Connect the `Fetcher` node to GitHub API.
- [ ] Add the `Suggester` node to draft PRs.
