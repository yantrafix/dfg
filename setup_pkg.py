"""Setup script for DFG DEEP FINANCE GROUP API package."""
import os
import sys

# Ensure the api package directory exists
api_dir = r"c:\Users\rc\Documents\DFG\api"
os.makedirs(api_dir, exist_ok=True)

# Create __init__.py for the api package
init_path = os.path.join(api_dir, "__init__.py")
with open(init_path, "w", encoding="utf-8") as f:
    f.write("# DFG DEEP FINANCE GROUP - API Package\n")
    f.write("# Top-level package for DFG DEEP FINANCE GROUP API\n")

# Also ensure v1 subpackage has __init__.py
v1_dir = os.path.join(api_dir, "v1")
os.makedirs(v1_dir, exist_ok=True)
v1_init = os.path.join(v1_dir, "__init__.py")
if not os.path.exists(v1_init):
    with open(v1_init, "w", encoding="utf-8") as f:
        f.write("# DFG DEEP FINANCE GROUP - API v1 Package\n")
        f.write("# Subpackage for versioned API endpoints\n")

# Ensure blueprints subpackage has __init__.py
blueprints_dir = os.path.join(v1_dir, "blueprints")
os.makedirs(blueprints_dir, exist_ok=True)
bp_init = os.path.join(blueprints_dir, "__init__.py")
if not os.path.exists(bp_init):
    with open(bp_init, "w", encoding="utf-8") as f:
        f.write("# DFG DEEP FINANCE GROUP - API v1 Blueprints\n")
        f.write("# Subpackage containing all API blueprints\n")

# Add the api package to sys.path so imports work
if api_dir not in sys.path:
    sys.path.insert(0, api_dir)

print("API package setup complete.")
print(f"API directory: {api_dir}")
print(f"v1 directory: {v1_dir}")
print(f"Blueprints directory: {blueprints_dir}")