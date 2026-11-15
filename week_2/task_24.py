new_lines = [
    "O111;2026-10-25;Madina;Karaganda;Books;Novel;4800;3",
    "O112;2026-10-28;Nurlan;Astana;Electronics;Headphones;25000;2",
    "O113;2026-10-30;Dana;Almaty;Stationery;Pen;350;two",
]

with open("orders.txt", encoding="utf-8") as f:
    content = f.read()

with open("orders.txt", "a", encoding="utf-8") as f:
    if not content.endswith("\n"):
        f.write("\n")
    for line in new_lines:
        f.write(line + "\n")

with open("orders.txt", encoding="utf-8") as f:
    file_lines = f.read().splitlines()

print("Жолдар саны:", len(file_lines))
