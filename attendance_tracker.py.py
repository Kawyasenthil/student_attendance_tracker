name=input("Enter student name: ")
working_days=int(input("Enter working days: "))
days_attended=int(input("Enter days attended: "))
print("******RESULT******")
print("Student name: "+str(name))
percentage=(int(days_attended)/int(working_days))*100
print("Attendance percentage: "+str(percentage)+"%")
if int(percentage)>=75 :
    print("Status: ELIGIBLE")
else:
    print("Status: NOT ELIGIBLE")