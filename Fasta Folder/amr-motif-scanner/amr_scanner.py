import re
from pathlib import Path 

# Sample bacterial plasmid segment containing a blaTEM-1 resistance promoter & start
filename = Path(__file__).parent /'plasmid.fasta'

plasmid_dna = '' # Creates empty box before reading the file
with open(filename, 'r') as f:
    for line in f:
        if'>' not in line:
            plasmid_dna = plasmid_dna + line.strip().upper()
plasmid_dna = plasmid_dna + line.strip().upper()

# 1. Build the Reverse Complement (the opposite side of the double-stranded DNA zipper)
# str.maketrans creates a decoder key swapping A<->T and C<->G
complement_table = str.maketrans('ACGT', 'TGCA')

# .translate swaps the letters, and [::-1] flips the string backwards (5' -> 3')
reverse_complement = plasmid_dna.translate(complement_table)[::-1]

print("Forward strand length:", len(plasmid_dna))
print("Reverse complement generated successfully!")
print("-" * 45)

# 2. Dictionary of search patterns (motifs)
# LEFT of colon = Human-readable label (Key) | RIGHT of colon = Regex search pattern (Value)
motifs = {
    "Bacterial Promoter + Start ([GT]A[TC]AAT...ATG)": r"[GT]A[TC]AAT.{10,45}ATG",
    "blaTEM-1 Active Site Signature": r"ATGAGTATTCAACATTTCCG"
}

# 3. Dictionary of both DNA strands to scan
# LEFT of colon = Strand label (Key) | RIGHT of colon = Actual DNA string (Value)
strands = {
    "Forward Strand (5' -> 3')": plasmid_dna,
    "Reverse Complement (3' -> 5')": reverse_complement
}

# 4. Double 'for' loop (Conveyor belt that automatically stops when items run out)
# .items() hands over BOTH the Key (caught by strand_name) and Value (caught by seq)
for strand_name, seq in strands.items():
    print(f"Scanning {strand_name}...")
    
    # Inner loop checks every motif pattern against the current DNA strand
    for motif_name, pattern in motifs.items():
        # re.finditer acts like a highlighter, collecting all matches into a list
        matches = list(re.finditer(pattern, seq))
        
        # 'if' statement (Security checkpoint): runs ONCE to check if at least 1 match exists
        if matches:
            # Loops through each highlighted match and stops automatically after the last one
            for m in matches:
                print(f"  [MATCH] {motif_name}")
                print(f"          Position: {m.start()} to {m.end()} | Sequence: {m.group()}")
        else:
            print(f"  [NONE]  {motif_name}")
