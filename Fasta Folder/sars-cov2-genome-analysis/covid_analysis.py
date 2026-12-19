from pathlib import Path

# Get the exact folder path where this Python script is saved
base_dir = Path(__file__).parent

# ==============================================================================
# 1. Load the SAMPLE / QUERY COVID sequence file (the variant you want to test)
# ==============================================================================
# Check for the sample file in the script's folder first, then one folder up (.parent)
sample_candidates = [
    base_dir / 'original_covid_sequence.fasta',
    base_dir.parent / 'original_covid_sequence.fasta',
    base_dir / 'variant_sequence.fasta',
    base_dir.parent / 'variant_sequence.fasta',
]

# Pick the first sample file from the list above that actually exists on your computer
filename = next((path for path in sample_candidates if path.exists()), None)

# Stop the program with a clear error if no sample file is found
if filename is None:
    raise FileNotFoundError(
        "Could not find your sample FASTA file (e.g., 'original_covid_sequence.fasta') "
        "in the script folder or Fasta Folder."
    )

# Create an empty string to store the full sample DNA sequence
sequence = ''
with open(filename, 'r') as f:
    for line in f:
        # Skip the FASTA header line (which always starts with '>')
        if '>' not in line:
            # Remove hidden newline spaces (.strip()), force uppercase (.upper()), and glue lines together
            sequence = sequence + line.strip().upper()

# Safety check: stop the script if the file was completely empty of DNA letters
if not sequence:
    raise ValueError(f"No nucleotide sequence found in {filename}")

print(f"Sample genome loaded: {filename.name}")
# Print the total number of DNA letters (base pairs)
print('Total base pairs:', len(sequence))
# Print only the first 50 letters (from index 0 up to 50)
print('First 50 bases:', sequence[:50])

# ==============================================================================
# 2. Count DNA bases and calculate percentages
# ==============================================================================
total_bases = len(sequence)
# Create a dictionary to hold the counts for all 4 DNA bases
counts = {'A': 0, 'T': 0, 'C': 0, 'G': 0}

for base in counts:
    # Count how many times the current base appears in the sequence
    counts[base] = sequence.count(base)
    # Calculate the percentage of that base out of the whole genome
    pct = (counts[base] / total_bases) * 100
    # Print the count and round the percentage to 2 decimal places (.2f)
    print(f"{base}: {counts[base]} ({pct:.2f}%)")

print('-' * 40)

# ==============================================================================
# 3. Find the first start codon (ATG) and the first IN-FRAME stop codon
# ==============================================================================
# Find the 0-based index where the first 'ATG' starts (-1 if not found)
start_index = sequence.find('ATG')
if start_index != -1:
    # Add 1 to convert Python's 0-based index into a 1-based biological genome position
    print(f"Start codon (ATG) found at position: {start_index + 1}")

# Store the 3 possible stop codons in a set for fast lookup
stop_codons = {'TAA', 'TAG', 'TGA'}

# Only search for a stop codon if 'ATG' was actually found
if start_index != -1:
    # Start right after 'ATG' (start_index + 3)
    # Stop at the boundary (len(sequence) - 2) so we don't grab broken 1- or 2-letter scraps
    # Jump 3 letters at a time (, 3) to stay in the exact biological reading frame
    for i in range(start_index + 3, len(sequence) - 2, 3):
        # Slice out a 3-letter codon starting at index 'i' and stopping right before 'i + 3'
        codon = sequence[i:i+3]
        
        # Check if this 3-letter chunk matches one of the 3 stop codons
        if codon in stop_codons:
            # Add 1 to 'i' to show the 1-based biological position, then stop the loop (break)
            print(f"First in-frame stop codon ({codon}) found at position: {i + 1}")
            break
    else:
        # This runs only if the loop finishes without ever hitting 'break'
        print("Stop codon not found")
else:
    print("Start codon not found")

print('-' * 40)

# ==============================================================================
# 4. Compare against the original Wuhan-Hu-1 reference to find mutations
# ==============================================================================
# Look strictly for reference files (kept separate from sample files so they never overlap)
ref_candidates = [
    base_dir / 'reference.fasta',
    base_dir.parent / 'reference.fasta',
    base_dir / 'covid_sequence.fasta',
    base_dir.parent / 'covid_sequence.fasta',
]

# Pick the first reference file that exists on your computer
ref_filename = next((path for path in ref_candidates if path.exists()), None)

# Stop with a clear error if no reference file is found
if ref_filename is None:
    raise FileNotFoundError(
        "Could not find the Wuhan-Hu-1 reference FASTA "
        "('reference.fasta' or 'covid_sequence.fasta')."
    )

# Safety guard: prevent comparing a file against itself
if filename.resolve() == ref_filename.resolve():
    raise ValueError(
        f"Sample and reference both resolved to the exact same file ({filename.name}). "
        "Please make sure your sample and reference have different file names."
    )

# Read, clean, and uppercase the reference DNA sequence
ref_sequence = ''
with open(ref_filename, 'r') as f:
    for line in f:
        if '>' not in line:
            ref_sequence = ref_sequence + line.strip().upper()

# Safety check: make sure the reference file wasn't empty
if not ref_sequence:
    raise ValueError(f"No nucleotide sequence found in {ref_filename}")

print(f"Reference genome loaded: {ref_filename.name}")

# Find the shorter sequence's length so the loop stops safely without crashing
min_length = min(len(sequence), len(ref_sequence))
# Start a counter at 0 to track single-base substitutions
mutations = 0

print("Scanning for mutations...")
# Loop through every base position from 0 up to the shorter genome's boundary
for i in range(min_length):
    # Check if the sample base does NOT match (!=) the reference base at the exact same spot
    if sequence[i] != ref_sequence[i]:
        mutations += 1
        # Print the mutation count, its 1-based biological position (i + 1), and the base change
        print(
            f"Mutation #{mutations} at position {i + 1}: "
            f"{ref_sequence[i]} -> {sequence[i]}"
        )

# Warn the user if one sequence is longer than the other (indicating insertions or deletions)
if len(sequence) != len(ref_sequence):
    print(
        f"Note - Sequence length difference: "
        f"reference={len(ref_sequence)}, sample={len(sequence)}"
    )

print(f"Total base substitutions found: {mutations}")
    
