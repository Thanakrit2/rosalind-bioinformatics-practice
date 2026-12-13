from pathlib import Path

# Points straight to 'covid_sequence.fasta' sitting right next to this script
filename = Path(__file__).parent / 'covid_sequence.fasta'

sequence = ''
with open(filename, 'r') as f:
    for line in f:
        if '>' not in line:
            sequence = sequence + line.strip()

print('Genome loaded successfully!')
print('Total base pairs:', len(sequence))
print('First 50 bases:', sequence[:50])

total_bases = len(sequence)
counts = {'A': 0, 'T': 0, 'C': 0, 'G': 0}

for base in counts:
    counts[base] = sequence.count(base)
    pct = (counts[base] / total_bases) * 100
    print(f"{base}: {counts[base]} ({pct:.2f}%)")

print('-' * 40)
# 3. Find the first start codon (ATG) and the first stop codon after it
start_index = sequence.find('ATG')
print(f"Start codon (ATG) found at index: {start_index} ")

stop_codons = {'TAA', 'TAG', 'TGA'}
for stop in stop_codons:
    stop_index = sequence.find(stop, start_index + 3)
    print(f"First {stop} stop codon found at index: {stop_index} ")
# 4. Compare against original Wuhan-Hu-1 reference to find mutations
ref_filename = Path(__file__).parent / 'reference.fasta'
ref_sequence = ''
with open(ref_filename,'r')as f:
    for line in f:
        if '>' not in line:
            ref_sequence = ref_sequence + line.strip()
#Compare only up to the length of the shorter sequence
min_length = min(len(sequence), len(ref_sequence))
mutations = 0 

print("Scanning for mutations ")
for i in range (min_length):
    if sequence[i] != ref_sequence[i]:
       mutations += 1
       print(f"Mutation #{mutations} at index {i}: {ref_sequence[i]} -> {sequence[i]}")
          
print(f"Total mutations found: {mutations}" )
    