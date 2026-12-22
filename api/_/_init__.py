# DFG DEEP FINANCE GROUP - API Package

import os
import sys

# Ensure the api package can be imported
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import v1 blueprints for auto-registration
try:
    from .v1 import blueprints as v1_blueprints
    from .v1.blueprints import *
except ImportError:
    pass
