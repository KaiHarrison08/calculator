from batch_calculator import process_calculation
from exam import tests, expected

for i in range(len(tests)):
    answer = process_calculation(tests[i][1], tests[i][0], tests[i][2])
    print(tests[i][0], tests[i][1], tests[i][2], "=", answer)
    if answer == expected[i]:
        print("Passed!")
    else:
        print("Failed..")
    
