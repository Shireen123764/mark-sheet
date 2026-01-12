# result

name=input("enter your Name:")
roll=int(input("enter your roll number:"))
english=int(input("subject english :"))
math=int(input("subject math :"))
chem=int(input("subject chem: "))
isl=int(input("subject isl: "))
sindhi=int(input("subject sindhi:"))

obtain=english+math+chem+isl+sindhi
print(f"Your obtain marks is: {obtain} ")
total=500
per=(obtain/total)*100

if per >=90:
   print(f"Dear student {name}, your percentage is this {per}%, \n congrats you get A+ Grade total marks:{total}")
elif per >=80:
   print(f"Dear student {name}, your percentage is this {per}%, \n congrats you get A Grade total marks:{total}")
elif per >=60:
   print(f"Dear student {name}, your percentage is this {per}%, \n congrats you get B Grade marks:{total}")

elif per >=50:
   print(f"Dear student {name}, your percentage is this {per}%, \n congrats you get C Grade marks:{total}")
   
elif per >=40:
   print(f"Dear student {name}, your percentage is this {per}%, \nyou're pass marks:{total}")
   
else:
    print(f"Dear student{name}, we are sorry you are fail")