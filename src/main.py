import os
import sys
from dotenv import load_dotenv

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

load_dotenv()

from src.orchestrator import TestAutomatorOrchestrator


def main():
    api_key = os.getenv("OPENAI_API_KEY", "")
    if not api_key:
        print("[!] OPENAI_API_KEY not configured in .env file.")
        sys.exit(1)

    data_dir = os.getenv("INPUT_DATA_DIR", "data")
    os.makedirs(data_dir, exist_ok=True)
    files = [f for f in os.listdir(data_dir) if os.path.isfile(os.path.join(data_dir, f))]
    print(f"[i] Found {len(files)} input file(s) in data/")

    for d in ["output/Requirement Agent", "output/Planning Agent", "output/Designer Agent",
              "output/Automator Agent", "output/Code Review Agent",
              "output/Test Lab Agent", "output/Test Report Agent"]:
        os.makedirs(d, exist_ok=True)

    orchestrator = TestAutomatorOrchestrator()

    try:
        result = orchestrator.run()
        print()
        print("=" * 70)
        print("  ✓ PIPELINE COMPLETED SUCCESSFULLY")
        print("=" * 70)
        print()
        print("  Generated output files:")
        for root, dirs, files in os.walk("output"):
            for f in files:
                path = os.path.join(root, f)
                size = os.path.getsize(path)
                print(f"    {path}  ({size} bytes)")
        print()
        if result:
            print("  Final result snippet:")
            print(f"  {result[:500]}...")
    except KeyboardInterrupt:
        print("\n\n[!] Pipeline interrupted.")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERROR] Pipeline failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
