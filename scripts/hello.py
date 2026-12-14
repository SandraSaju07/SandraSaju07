import sys
from datetime import datetime, timezone

print("=" * 40)
print("WELCOME TO MY GITHUB AUTOMATION LAB")
print("=" * 40)

print(f"Python version: {sys.version}")
print(f"Current UTC time: {datetime.now(timezone.utc)}")

print("Sucessfully executed Python script in GitHub Actions workflow!")
