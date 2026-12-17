encoded_rows = [
    "",
    "",
    "",
    "",
    "",
    "",
    "",
    "",
    ""
]

symbol_map = {
    "◆": "1",
    "·": "0"
}

print("\nRECOVERED PATTERN:\n")

for row in encoded_rows:
    visual = "".join(
        "◆" if symbol_map[s] == "1" else "\u00A0"
        for s in row
    )
    print(visual)