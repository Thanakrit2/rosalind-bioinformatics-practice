# Create an empty string to hold the clean Reference DNA
ref_sequence = ""

# Open 'reference.fasta' in read mode ("r") as 'f' (short for file) and close it automatically when done
with open("reference.fasta", "r") as f:
    # Read the reference file one line at a time
    for line in f:
        # Skip the title line at the top that starts with '>'
        if ">" not in line:
            # Remove the invisible 'Enter' key (\n) at the end of the line and glue the DNA together
            ref_sequence += line.strip()

# Create an empty string to hold the clean Patient/Sample DNA
sample_sequence = ""

# Open 'sample.fasta' in read mode ("r") as 'f'
with open("sample.fasta", "r") as f:
    # Read the sample file one line at a time
    for line in f:
        # Skip the '>' title line so we only grab DNA letters
        if ">" not in line:
            # Strip off the invisible 'Enter' key and glue the sample DNA together
            sample_sequence += line.strip()

# Find whichever DNA sequence is shorter so Python doesn't crash at the end if lengths differ
limit = min(len(ref_sequence), len(sample_sequence))

# Start our mutation counter scoreboard at zero
mutations = 0 

# Create (or overwrite) a report file in write mode ("w") and nickname it 'report'
with open("fasta_mutation_report.txt", "w") as report:
    # Write the report title at the top and press 'Enter' twice (\n\n) for a blank line
    report.write("FASTA Mutation Report\n\n")

    # Loop through every DNA position from 0 up to the end of the shorter sequence
    for i in range(limit):
        # Check if the letter at position 'i' in the reference does NOT match (!=) the sample
        if ref_sequence[i] != sample_sequence[i]:
            # Add 1 to our mutation counter
            mutations += 1
            # Build the finding message (i + 1 turns computer 0-counting into human 1-counting) and press 'Enter' (\n)
            result_line = f"Mutation found at position {i + 1}: {ref_sequence[i]} changed to {sample_sequence[i]}\n"
            # Print the finding onto your screen
            print(result_line)
            # Save the finding into the report file with an extra blank line (\n)
            report.write(result_line + "\n")

    # Once the loop finishes checking every letter, print the final total on screen
    print(f"Total number of mutations: {mutations}")
    # Write the final total at the very bottom of the report file
    report.write(f"\nTotal number of mutations: {mutations}\n")