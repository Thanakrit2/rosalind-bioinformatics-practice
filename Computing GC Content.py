with open(r"C:\Users\leoas\Downloads\rosalind_gc.txt") as file:
    lines = file.read().splitlines()
samples = {}
current_name= ""




for line in lines:
    if line.startswith(">"):
        current_name = line[1:]
        samples[current_name] = ""
    else:
        samples[current_name] += line

winner_name = ""
highest_gc = 0

for name, dna in samples.items():
    gc_count = (dna.count("G") + dna.count("C")) / len(dna) * 100
    if gc_count > highest_gc:
        highest_gc = gc_count
        winner_name = name
print(winner_name)
print(highest_gc)


