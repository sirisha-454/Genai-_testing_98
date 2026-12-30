#Rules:
#Marks should be between 0 and 100
#Negative marks invalid
#Marks greater than 100 invalid

#1.create your ownclass of Exception
#2.inherit parent class->Exception
class InvalidMarksError(Exception):
    pass

def validate_marks(marks):
    if marks <0 or marks >100:
        raise InvalidMarksError("Invalid marks: Marks should be between 0 and 100.")
    print("Valid marks:", marks)

try:
  validate_marks(-20)
except InvalidMarksError as e:
    print("Error:", e)