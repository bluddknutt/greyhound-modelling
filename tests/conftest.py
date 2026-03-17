import sys
import os

# Add src/ to the path so tests can import fasttrack, mapping, etc.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
