import os 
with open("samplefile.txt","r") as file:
    # 1. Look through all files in the current folder and grab the first .txt file
    filename = ""
    for item in os.listdir():
        if os.path.isfile(item) and item.endswith(".txt"):
            filename = item 
            break
# 2. Run your exact same detector using the filename Python found!
if filename != "":
    with open(filename, "r") as file:
        lines = file.read().splitlines()

    reference_dna = lines[0]
    patient_dna = lines[1]
    mutations = 0

    with open("mutation_report.txt", "w") as report:
        report.write(f"Report for file {filename}/n/n")

        for i in range(len(reference_dna)):
            if reference_dna[i] != patient_dna[i]:
                mutations = mutations + 1
                result_line = (f"Mutation found at position {i + 1}: {reference_dna[i]} changed to {patient_dna[i]}\n")
                print(result_line) # # Prints to your screen
                report.write(result_line + "\n") # 2. Saves to mutation_report.txt
        print(f"Total number of mutations: {mutations}")
        
        report.write(f"\nTotal number of mutations: {mutations}\n")  # 3. Saves final count
    
        



if os.path.exists(filename):
  #os.remove(filename)
  print(f"Cleanup completed:'{filename}' has been deleted.") 

else:
    print("found no files to delete ")