marks = {}

phy = int(input("Physics :"))
chem = int(input("Chemistry :"))
math = int(input("Maths :"))

marks.update({"physics" : phy})
marks.update({"chemistry" : chem})
marks.update({"maths" : math})

print(marks)