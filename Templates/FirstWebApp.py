from pathlib import Path
import os

# Print the current file path
print(__file__)

# Create a Path object for the current file
b = Path(__file__)
print(b)

# Get the parent directory of the current file
bb = b.parent
print(bb)

# Get the grandparent directory of the current file
bbb = bb.parent
print(bbb)

# Join the grandparent directory with "Templates"
bc = os.path.join(bbb, "Templates")
print(bc)
