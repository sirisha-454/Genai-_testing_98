class Testcase:
    def __init__(self, question, input_data, expected_output, actual_result):
        self.question = question
        self.input_data = input_data
        self.expected_output = expected_output
        self.actual_result = actual_result


    def display(self):
            print(f"Question: {self.question}|")
            print(f"Input Data: {self.input_data}")
            print(f"Expected Output: {self.expected_output}")
            print(f"Actual Result: {self.actual_result}")
            print(f"Status: {self.evaluate_result()}")
     
    def evaluate_result(self):
            if self.actual_result == self.expected_output:
               return "Pass"
            else:
              return "Fail"

testcase1 = Testcase("what is java?", "java is a programming language", "java is a programming language", "java is a programming language")
testcase2 = Testcase("what is python?", "python is a programming language", "python is a programming language", "python is a object-oriented programming language")

testcases = [testcase1, testcase2]
for testcase in testcases:
    testcase.display()
    print()