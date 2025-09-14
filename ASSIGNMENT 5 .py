
Student_Marks={'Alice':50 ,'Max':70,}
name=input('enter the students name = ')
if name in  Student_Marks:
    print(f"{name}'s marks:{Student_Marks[name]}")
else:
    print("Student name not found")
    



    #task2

numbers=list(range(1,11))

first_five_numbers=numbers[:5]
reverse_list= first_five_numbers[::-1]
print("original list = ",numbers)
print('first_five_numbers = ',first_five_numbers)
print("Reverse_first_five_numbers = ",reverse_list)