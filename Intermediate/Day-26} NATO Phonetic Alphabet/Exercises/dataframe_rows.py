import pandas
student_dict = {
    "students":["Angela","Dave"],
    "score":[9,90]
}
#Converts dictionary to a matrix
student_data_frame = pandas.DataFrame(student_dict)
print(student_data_frame)

#
for(index, row) in student_data_frame.iterrows():
    if row.students =="Angela":
        print(row.score)
