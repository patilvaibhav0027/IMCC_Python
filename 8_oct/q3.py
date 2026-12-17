#create a dictionary for a library
library = {
    101: {"Book Name": "Python" ,"Name":"Aditi", "BookId": },
    102: {"Book Name": "Python" ,"Name": "Ayush","BookId": },
    103: {"Book Name":"Python" ,"Name": "Chinmay", "BookId":},
    104: {"Book Name":"Python"  ,"Name": "Piyush", "BookId":},
    105: {"Book Name": "Python" ,"Name": "Aarin", "BookId":}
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