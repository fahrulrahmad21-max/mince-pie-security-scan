LINE = "My crumb sensor flagged it as a security risk, so I neutralized the last mince pie before Grandma could weaponize the good plates."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
