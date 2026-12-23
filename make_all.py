import copy
import json
import os
import subprocess
import sys

SURNAME = "Фамилия"   # <-- впиши свою фамилию

# номер: (порог посещаемости, посещаемость, работ, часов)
TICKETS = {
    "01": (50, 79, 11, 7),   "02": (55, 86, 10, 11),  "03": (60, 61, 9, 8),
    "04": (50, 82, 10, 14),  "05": (55, 59, 6, 12),   "06": (60, 70, 16, 7),
    "07": (50, 87, 10, 10),  "08": (55, 76, 14, 6),   "09": (60, 63, 8, 10),
    "10": (50, 70, 15, 10),  "11": (55, 67, 16, 14),  "12": (60, 71, 9, 11),
    "13": (50, 63, 9, 5),    "14": (55, 61, 13, 9),   "15": (60, 76, 15, 5),
    "16": (50, 72, 13, 14),  "17": (55, 86, 13, 8),   "18": (60, 87, 15, 14),
    "19": (50, 73, 10, 12),  "20": (55, 68, 7, 3),    "21": (60, 77, 14, 8),
}

with open("solution.ipynb", encoding="utf-8") as f:
    template = json.load(f)

for num, (thr, att, hw, hrs) in TICKETS.items():
    folder = f"{num}_{SURNAME}"
    os.makedirs(folder, exist_ok=True)
    nb = copy.deepcopy(template)

    for cell in nb["cells"]:
        src = "".join(cell["source"])
        src = (src
               .replace('TICKET_NUM = "01"', f'TICKET_NUM = "{num}"')
               .replace("ATTENDANCE_THRESHOLD = 50", f"ATTENDANCE_THRESHOLD = {thr}")
               .replace("'attendance': [79],", f"'attendance': [{att}],")
               .replace("'homework': [11],", f"'homework': [{hw}],")
               .replace("'study_hours': [7]", f"'study_hours': [{hrs}]"))
        cell["source"] = src.splitlines(keepends=True)

    path = os.path.join(folder, "solution.ipynb")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(nb, f, ensure_ascii=False, indent=1)

    subprocess.run([sys.executable, "-m", "nbconvert", "--to", "notebook",
                    "--execute", "--inplace", path], check=True)
    print(f"Готово: {folder}")

print("Все 21 билета готовы.")