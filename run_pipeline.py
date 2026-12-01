
import subprocess
import sys

print("\n========== STARTING ETL PIPELINE ==========\n")

# Step 1: Extract data
print("\nSTEP 1: EXTRACTING DATA")
subprocess.run([sys.executable, "src/extract.py"], check=True)

# Step 2: Transform data
print("\nSTEP 2: TRANSFORMING DATA")
subprocess.run([sys.executable, "src/transform.py"], check=True)

# Step 3: Load data into PostgreSQL
print("\nSTEP 3: LOADING DATA")
subprocess.run([sys.executable, "src/load.py"], check=True)

print("\n========== ETL PIPELINE COMPLETED ==========")
