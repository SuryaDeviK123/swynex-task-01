
import subprocess
import sys

print("\n===== SWYNEX TASK 01 =====")

print("\n1. Building Inventory...")
a = subprocess.run(
    [sys.executable, "scripts/build_inventory.py"]
)

if a.returncode != 0:
    sys.exit("Inventory generation failed!")

print("\n2. Running Validation...")
b = subprocess.run(
    [sys.executable, "scripts/run_validation.py"]
)

if b.returncode != 0:
    sys.exit("Validation failed!")

print("\n===== PROJECT COMPLETED =====")
