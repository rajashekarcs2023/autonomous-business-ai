"""
CLI entry point for the autonomous business AI.
Usage:
    python cli.py sell      — start the seller agent
    python cli.py buy       — run the buyer agent
    python cli.py discover  — discover marketplace agents
    python cli.py setup     — register agent and plans
"""

import sys


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    command = sys.argv[1].lower()

    if command == "sell":
        from seller import app
        import uvicorn
        uvicorn.run(app, host="0.0.0.0", port=4000)
    elif command == "buy":
        from buyer import main as buyer_main
        buyer_main()
    elif command == "discover":
        from discover import list_sellers, list_buyers
        list_sellers()
        list_buyers()
    elif command == "setup":
        import setup  # noqa: F401
    else:
        print(f"Unknown command: {command}")
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
