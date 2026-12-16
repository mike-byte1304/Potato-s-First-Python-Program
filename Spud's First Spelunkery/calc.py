
# YOOO My first python project, experimenting with variables, operators and arithmetic! It took me around ~30mins for the raw base, then another 30 mins for refinements and I couldn't decide on what to write for each grade lol

intro = "Yo wsg. This is a percentage calculator for students to calculate their percentage in exams, specifically for CBSE Board students. Enjoy pookies! :)"
print(intro)

English_Marks = int(input("Enter your English marks (Out of 80): "))
Maths_Marks = int(input("Enter your Maths marks (Out of 80): "))
Social_Studies_Marks = int(input("Enter your Social Studies marks (Out of 80): "))
Science_Marks = int(input("Enter your Science marks (Out of 80): "))
Hindi_Sanskrit_Marks = int(input("Enter your Hindi/Sanskrit marks (Out of 80): "))

total = English_Marks + Maths_Marks + Social_Studies_Marks + Science_Marks + Hindi_Sanskrit_Marks 
percent = (total / 400) * 100
percentage_rounded = round(percent, 3)

if percent >= 91:
    grade = "A+"
if percent >= 81 and percent < 91:
    grade = "A"
if percent >= 71 and percent < 81:
    grade = "B+"
if percent >= 61 and percent < 71:
    grade = "B"
if percent >= 51 and percent < 61:
    grade = "C+"
if percent >= 41 and percent < 51:
    grade = "C"
if percent >= 33 and percent < 41:
    grade = "D"
if percent < 33:
    grade = "F (Fail)"

print(f"Your total marks are {total} out of 500.")
print(f"Your percentage is {percentage_rounded}%.")

if grade == "A+":
    print("Bhaisaab, ye aloo nahi hai, YE TOH ALLU HAI.") 
if grade == "A":
    print("Arey wah! Full mass performance, boss.")
if grade == "B+":
    print("Solid performance, macha. Keep cooking.")
if grade == "B":
    print("Not bad, not bad. Thoda aur tadka chahiye.")
if grade == "C+" or grade == "C":
    print("Potential toh hai. Bas thoda aur mehnat, boss.")
if grade == "D":
    print("Aloo thoda kaccha reh gaya. Next time pakka.")
if grade == "F (Fail)":
    print("Brotato, you've been mildly deep-fried. LOCK IN.")