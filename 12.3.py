with open("en-ru.txt", encoding="utf-8") as f:
    lines = f.readlines()
ru_en = {}
for line in lines:
    line = line.strip()
    if not line or " - " not in line:
        continue
    eng, rus = line.split(" - ")
    for r in rus.split(", "):
        if r not in ru_en:
            ru_en[r] = []
        ru_en[r].append(eng)
with open("ru-en.txt", "w", encoding="utf-8") as f:
    for r in sorted(ru_en.keys()):
        eng_all = ", ".join(sorted(ru_en[r]))
        f.write(f"{r} - {eng_all}\n")

