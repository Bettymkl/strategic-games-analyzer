import os
import sys
import subprocess


def run_step(description: str, script_name: str, cwd: str) -> None:
    """
    Run a step in the pipeline by executing a script inside the src directory.
    If the script fails, exit the program with an error message.
    """
    print(f"\n[INFO] {description} ({script_name})")
    try:
        subprocess.run(
            [sys.executable, script_name],
            cwd=cwd,
            check=True,
            capture_output=True,
            text=True,
        )
        print(f"[OK] {description} completed successfully.")
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] {description} failed.\n")
        print("stderr output:")
        print(e.stderr)
        sys.exit(1)


def check_results(results_dir: str) -> None:
    """
    Check that the results directory contains output files.
    If empty, exit with an error.
    """
    print("\n[INFO] Checking results directory...")

    if not os.path.exists(results_dir):
        print(f"[ERROR] Results directory not found at: {results_dir}")
        sys.exit(1)

    files = os.listdir(results_dir)
    if not files:
        print(f"[ERROR] No results found in {results_dir}. Exiting.")
        sys.exit(1)

    print(f"[OK] Results found ({len(files)} files):")
    for f in files:
        print(f"   - {f}")


def main() -> None:
    # Directories
    base_dir = os.path.dirname(os.path.abspath(__file__))
    src_dir = os.path.join(base_dir, "src")
    results_dir = os.path.join(base_dir, "results")

    print("=== Strategic Games Analyzer Pipeline ===\n")

    # Step 1: Train or load the Q-learning agent
    run_step("Training or loading Q-learning agent", "train_q_agent.py", src_dir)

    # Step 2: Run experiments / simulations
    run_step("Running experiments", "experiments.py", src_dir)

    # Step 3: Check that results were produced
    check_results(results_dir)

    print("\n=== Pipeline completed successfully ===")
    print("All results are saved in the 'results' directory.\n")


if __name__ == "__main__":
    main()
