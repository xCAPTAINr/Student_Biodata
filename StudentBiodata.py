student = {}

while True:
    print("-------Student Biodata-------\n \
    1:-Add Student Data \n \
    2:-View Student Data \n \
    3:-check Student Data \n \
    4:-Exit")

    
    select = int(input("Enter your choice (1,2,3,4):-"))

    if select == 1:
        name = input("Enter Student Name:-")
        age = int(input("Enter Student Age:-"))
        marks = int(input("Enter Student Marks:-"))
        student[name] = {
            "Age": age,
            "Marks": marks
        }
        print("Student Data Added Successfully!!")

    elif select == 2:
        if not student:
            print("No student found")

        else:
            for name,data in student.items():
             print("Name: ", name,"\n","Age: ", data["Age"],"\n","Marks: ", data["Marks"])

    elif select == 3:
        name = input("Enter Student Name to Check:-")
        if name in student:
            marks = student[name]["Marks"]

            if marks >= 40:
                print("PASS!!")

            else:
                print("FAIL!!")

        else:
            print("Student Not Found!!")

    elif select == 4:
        print("Exiting the program...")
        break

    else:
        print("Invalid Choice!! Please Try Again!!")

