"""Print the contest tagline and save it when the output path is writable."""
entry = "The only hire that arrives with its own salary: an agent winning coding bounties on make.fun."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
