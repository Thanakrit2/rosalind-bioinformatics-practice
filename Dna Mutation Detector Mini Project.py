# Load Python's Operating System (os) tools so we can look at files and folders
import os 

# Create an empty "sticky note" variable to hold the name of the DNA file we find
filename = ""

# 1. Look through every item inside our current project folder one by one
for item in os.listdir():
    # Check 3 things: it is a real file (not a folder), ends with .txt, AND isn't our old report
    if os.path.isfile(item) and item.endswith(".txt") and item != "mutation_report.txt":
        # Write that file's name onto our sticky note
        filename = item 
        # Stop searching the folder because we found our first DNA file
        break

# 2. Only run the DNA detector if our sticky note is NOT empty (meaning we found a file)
if filename != "":
    # Safely open the DNA file in read mode ("r") and close it automatically when done
    with open(filename, "r") as file:
        # Read the whole file and chop it at every 'Enter' key into a list of lines
        lines = file.read().splitlines()

    # Grab line 1 (computer position 0) as the healthy reference DNA
    reference_dna = lines[0]
    # Grab line 2 (computer position 1) as the patient's DNA
    patient_dna = lines[1]
    # Start our mutation counter at zero
    mutations = 0

    # Create (or overwrite) a new report file in write mode ("w") and close it safely at the end
    with open("mutation_report.txt", "w") as report:
        # Write the title at the top of the report and press 'Enter' twice (\n\n)
        report.write(f"Report for file {filename}\n\n")

        # Count how many letters are in the reference DNA and loop through each position (i)
        for i in range(len(reference_dna)):
            # Check if the letter at position 'i' in the reference does NOT match the patient's letter
            if reference_dna[i] != patient_dna[i]:
                # Add 1 to our mutation counter
                mutations = mutations + 1
                # Build the finding message (i + 1 turns computer 0-counting into human 1-counting)
                result_line = f"Mutation found at position {i + 1}: {reference_dna[i]} changed to {patient_dna[i]}\n"
                # Print the finding onto your screen
                print(result_line) 
                # Save the finding into mutation_report.txt with an extra blank line (\n)
                report.write(result_line + "\n") 
        
        # Once the loop finishes checking every letter, print the final count on screen
        print(f"Total number of mutations: {mutations}")
        # Write the final count at the very bottom of mutation_report.txt
        report.write(f"\nTotal number of mutations: {mutations}\n")  

# 3. Cleanup section: check if the original DNA file still exists in the folder
if os.path.exists(filename):
    # Remove the '#' below when you are ready for Python to actually delete the input file
    # os.remove(filename)
    print(f"Cleanup completed: '{filename}' has been deleted.") 
else:
    # Print this if no DNA file was found in the folder to begin with
    print("Found no files to delete.")
