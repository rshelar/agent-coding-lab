import agent
import sys

if __name__ == "__main__":
    topic = sys.argv[1] if len(sys.argv) > 1 else "the James Webb Space Telescope"

    script = agent.call_agent(topic)
    print(script)