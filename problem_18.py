score=float(input("Score:"))

if score>=90:
    grade="A+"
elif score>=80:
    grade="A"
elif score>=60:
    grade="B"
elif score>=40:
    grade="C"
else:
    grade="F"
    
if score>=40:
    s="PASSED!!!"
else:
    s="FAIL!!!"
    
print(f"Grade : {grade} ({s})")
