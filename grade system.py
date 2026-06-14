score = {"Kritik" : 100, "Joey" : 75, "Sam" : 80, "Amanda" : 65, "Raj" : 95}
print(score)
total = 0
for j in score.values():
    total+=j
avg = total // 5
print(" The average score is ",avg)
top_scorer = max(score.values())
for i,j in score.items():
    if j == top_scorer:
        print(f"The highest scorer is {i} with {j}.")
bottom_scorer = min(score.values())
for i,j in score.items():
    if j == bottom_scorer:
        print(f"The lowest scorer is {i} with {j}.")
name = input(print("Which student's name and score do you want?"))
print(score.get(name,"Sorry but no student with this name found."))