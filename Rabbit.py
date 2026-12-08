adults = 0 
babies = 1
new_babies = 0
months = 36
k = 5

for month in range(1 , months):
    new_babies = adults * k
    adults = adults + babies
    babies = new_babies
    total_mature_rabbits = adults + babies

print(total_mature_rabbits)