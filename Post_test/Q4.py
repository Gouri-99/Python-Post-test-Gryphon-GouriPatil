class InvalidAgeError:
    pass
class InvlaidMarksError:
    pass
try:
    name=input("Enter student's name ")
    age= int(input("Enter student's age"))
    marks= int(input("Enter student's marks"))

    if age< 15 or age>30:
        raise InvalidAgeError("Invalid age")
    if marks<0 or marks>100:
        raise InvlaidMarksError("Invalid marks")
    
except InvalidAgeError as e:
    print(e)
except InvlaidMarksError as e:
    print(e)
finally:
     print("Resgisration complete")    

