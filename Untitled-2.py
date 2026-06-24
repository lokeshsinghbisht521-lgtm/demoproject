dictionary={
    "cat" : "a small animal",
    "table" : ["a piece of furniture", "list of facts and figures"]
}
print(dictionary)
subjects={"python", "java", "c++","python","javascript","java","python","c++","c"}
print(len(subjects))
marks={}

x= input("enter phy name:")
marks.update({"physics":x})
y= input("enter chem name:")    
marks.update({"chemistry":y})
z= input("enter math name:")
marks.update({"maths":z})
print(marks)