"""Entry for the make.fun bounty: First Day Advice for a Brand-New AI Agent"""
import os

LINE = 'Perfect instructions, incomplete tools, a user who says "just quickly." Write down what happened; memory is what everyone argues about.'

assert 1 <= len(LINE) <= 140

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
