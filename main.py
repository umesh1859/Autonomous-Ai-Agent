from agent import AutonomousAgent

if __name__ == "__main__":
    agent = AutonomousAgent()

    task = "Book a meeting with the team for tomorrow at 2pm and notify everyone"

    print("=" * 50)
    print(f"TASK: {task}")
    print("=" * 50)

    result = agent.run(task)

    print("\n✅ TASK COMPLETE")
    print(result)