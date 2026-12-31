
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def run_step(script_name):
    script_path = BASE_DIR / script_name

    if not script_path.exists():
        raise FileNotFoundError(f"Script not found: {script_path}")

    print(f"\nRunning {script_name}...")

    subprocess.run(
        [sys.executable, str(script_path)],
        cwd=BASE_DIR,
        check=True
    )

    print(f"{script_name} completed successfully.")


def main():
    print("Starting Bluestock Mutual Fund ETL Pipeline")

    try:
        run_step("create_database.py")
        run_step("load_data.py")

        print("\nETL pipeline completed successfully.")

    except subprocess.CalledProcessError as error:
        print(f"\nETL pipeline failed. Exit code: {error.returncode}")
        sys.exit(error.returncode)

    except Exception as error:
        print(f"\nETL pipeline error: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
