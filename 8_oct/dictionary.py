students = {
    101: {"Name": "Aditi", "scores":[70, 85, 90]},
    102: {"Name": "Ayush", "scores": [90, 85, 60]},
    103: {"Name": "Chinmay", "scores": [45, 75, 40]},
    104: {"Name": "Piyush", "scores": [70, 84, 50]},
    105: {"Name": "Aarin", "scores": [95, 85, 75]}
}

#calulate average score and flag pass/fail
for sid, details in students.items():
    avg= sum(details ["scores"]) / len(details["scores"])
    details["Average"]= avg
    details["Passed"]= avg >= 50 #boolean flag

#print names of students who passed
print("Students who passed: ")
for sid, details in students.items():
    if details["Passed"]:
        print(details["Name"])