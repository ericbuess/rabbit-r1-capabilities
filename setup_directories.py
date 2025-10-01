#!/usr/bin/env python3
import os

# Create the required directory structure
directories = [
    './final',
    './final/capabilities',
    './final/setup-guide',
    './final/examples',
    './research',
    './research/official-docs',
    './research/community-resources',
    './research/technical-specs',
    './temp'
]

for directory in directories:
    os.makedirs(directory, exist_ok=True)
    print(f"Created directory: {directory}")

print("Directory structure setup complete!")