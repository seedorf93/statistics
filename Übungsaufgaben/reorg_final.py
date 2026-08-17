#!/usr/bin/env python
# -*- coding: utf-8 -*-

# Read backup file
with open('aufgaben_wahrscheinlichkeitsverteilungen_backup.tex', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Section boundaries (0-indexed line numbers)
sections = {
    1: 36,
    2: 83,
    3: 128,
    4: 224,
    5: 301,
    6: 387,   # Bernoulli (aktuell)
    7: 461,   # Binomial (aktuell)
    8: 552,   # Erwartungswert stetig
    9: 608,   # Empirie
    10: 685,  # Verteilungsfunktion stetig
    11: 764,  # Bernoulli (Duplikat)
    12: 838,  # Binomial (Duplikat)
    13: 922,  # Poisson
    14: 1014, # Hypergeometrisch
}

end_doc = 1106

def get_section_lines(num):
    """Extract lines for a given section"""
    start = sections[num]
    # Find next section or end
    next_line = end_doc
    for n in sorted(sections.keys()):
        if n > num:
            next_line = sections[n]
            break
    return lines[start:next_line]

# Build new document with desired order:
# 1-5: Keep (preamble + sections 1-5)
# 6-9: Bernoulli (11), Binomial (12), Poisson (13), Hypergeom (14)
# 10: Verteilungsfunktion stetig (10)
# 11-14: Erwartungswert diskret, Varianz, Erwartungswert stetig (8), Empirie (9)

new_content = []

# Preamble + sections 1-5
new_content.extend(lines[0:sections[6]])

# Section 6: Bernoulli (from section 11)
sec11_lines = get_section_lines(11)
# Change "Aufgabenpaar 11" to "Aufgabenpaar 6"
for line in sec11_lines:
    new_content.append(line.replace('Aufgabenpaar 11:', 'Aufgabenpaar 6:'))

# Section 7: Binomial (from section 12)
sec12_lines = get_section_lines(12)
for line in sec12_lines:
    new_content.append(line.replace('Aufgabenpaar 12:', 'Aufgabenpaar 7:'))

# Section 8: Poisson (from section 13)
sec13_lines = get_section_lines(13)
for line in sec13_lines:
    new_content.append(line.replace('Aufgabenpaar 13:', 'Aufgabenpaar 8:'))

# Section 9: Hypergeom (from section 14)
sec14_lines = get_section_lines(14)
for line in sec14_lines:
    new_content.append(line.replace('Aufgabenpaar 14:', 'Aufgabenpaar 9:'))

# Section 10: Verteilungsfunktion stetig (from section 10 - keep as is)
new_content.extend(get_section_lines(10))

# Section 11: Erwartungswert stetig (from section 8)
sec8_lines = get_section_lines(8)
for line in sec8_lines:
    new_content.append(line.replace('Aufgabenpaar 8:', 'Aufgabenpaar 11:'))

# Section 12: Empirie (from section 9)
sec9_lines = get_section_lines(9)
for line in sec9_lines:
    new_content.append(line.replace('Aufgabenpaar 9:', 'Aufgabenpaar 12:'))

# End document
new_content.append(r'\end{document}')
new_content.append('\n')

# Write new file
with open('aufgaben_wahrscheinlichkeitsverteilungen.tex', 'w', encoding='utf-8') as f:
    f.writelines(new_content)

print("✓ Created new file with correct order:")
print("  1-5: Grundlagen")
print("  6-9: Bernoulli, Binomial, Poisson, Hypergeometrisch")
print("  10: Verteilungsfunktion stetig")
print("  11-12: Erwartungswert stetig, Empirie vs. Theorie")
