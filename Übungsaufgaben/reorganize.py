import re

# Read backup file
with open('aufgaben_wahrscheinlichkeitsverteilungen_backup.tex', 'r', encoding='utf-8') as f:
    content = f.read()

# Split into lines for easier processing
lines = content.split('\n')

# Find section boundaries
section_map = {}
for i, line in enumerate(lines):
    if r'\section*{Aufgabenpaar' in line:
        # Extract number
        match = re.search(r'Aufgabenpaar (\d+):', line)
        if match:
            num = int(match.group(1))
            section_map[num] = i
            print(f"Found section {num} at line {i}")

# Find end of document
end_idx = None
for i, line in enumerate(lines):
    if r'\end{document}' in line:
        end_idx = i
        print(f"Found end at line {i}")
        break

# Extract sections
def extract_section(start_num):
    start = section_map.get(start_num)
    if start is None:
        return None

    # Find next section or end
    next_start = end_idx
    for num in sorted(section_map.keys()):
        if num > start_num:
            next_start = section_map[num]
            break

    return '\n'.join(lines[start:next_start])

# Build new document with correct order:
# 1-5: Keep as is (lines 0 to section 6)
# 6-9: Insert Bernoulli, Binomial, Poisson, Hypergeom (from sections 11-14)
# 10: Insert Verteilungsfunktion stetig (from section 10)
# 11-14: Insert Erwartungswert/Varianz (from sections 6-9 in old file, but those are wrong)

print("\nExtracting preamble (lines 0 to section 6)...")
preamble_end = section_map.get(6, 0)
preamble = '\n'.join(lines[0:preamble_end])

print("Sections found:", sorted(section_map.keys()))
