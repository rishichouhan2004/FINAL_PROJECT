print("\n======================================")
print("        PYTHON QUIZ GAME")
print("======================================")

while True:

    score = 0
    question = 1

    while question <= 10:

        match question:

            case 1:
                print("\nQ1. Who is known as the Father of Computer?")
                print("1. Charles Babbage")
                print("2. Alan Turing")
                print("3. Bill Gates")
                print("4. Steve Jobs")

                ans = int(input("Enter Your Answer : "))
                if ans == 1:
                    print("Correct Answer")
                    score += 1
                else:
                    print("Wrong Answer")
                    print("Correct Answer is Charles Babbage")

            case 2:
                print("\nQ2. Which language is used for AI?")
                print("1. HTML")
                print("2. Python")
                print("3. CSS")
                print("4. C")

                ans = int(input("Enter Your Answer : "))
                if ans == 2:
                    print("Correct Answer")
                    score += 1
                else:
                    print("Wrong Answer")
                    print("Correct Answer is Python")

            case 3:
                print("\nQ3. What is the full form of CPU?")
                print("1. Central Process Unit")
                print("2. Central Processing Unit")
                print("3. Computer Processing Unit")
                print("4. Central Power Unit")

                ans = int(input("Enter Your Answer : "))
                if ans == 2:
                    print("Correct Answer")
                    score += 1
                else:
                    print("Wrong Answer")
                    print("Correct Answer is Central Processing Unit")

            case 4:
                print("\nQ4. Which device is an Output Device?")
                print("1. Keyboard")
                print("2. Mouse")
                print("3. Monitor")
                print("4. Scanner")

                ans = int(input("Enter Your Answer : "))
                if ans == 3:
                    print("Correct Answer")
                    score += 1
                else:
                    print("Wrong Answer")
                    print("Correct Answer is Monitor")

            case 5:
                print("\nQ5. Which company developed Python?")
                print("1. Microsoft")
                print("2. Google")
                print("3. CWI")
                print("4. Apple")

                ans = int(input("Enter Your Answer : "))
                if ans == 3:
                    print("Correct Answer")
                    score += 1
                else:
                    print("Wrong Answer")
                    print("Correct Answer is CWI")

            case 6:
                print("\nQ6. Which symbol is used for comments in Python?")
                print("1. //")
                print("2. #")
                print("3. /* */")
                print("4. --")

                ans = int(input("Enter Your Answer : "))
                if ans == 2:
                    print("Correct Answer")
                    score += 1
                else:
                    print("Wrong Answer")
                    print("Correct Answer is #")

            case 7:
                print("\nQ7. Which keyword is used for loop in Python?")
                print("1. repeat")
                print("2. loop")
                print("3. for")
                print("4. iterate")

                ans = int(input("Enter Your Answer : "))
                if ans == 3:
                    print("Correct Answer")
                    score += 1
                else:
                    print("Wrong Answer")
                    print("Correct Answer is for")

            case 8:
                print("\nQ8. Which data type stores True or False?")
                print("1. int")
                print("2. float")
                print("3. bool")
                print("4. str")

                ans = int(input("Enter Your Answer : "))
                if ans == 3:
                    print("Correct Answer")
                    score += 1
                else:
                    print("Wrong Answer")
                    print("Correct Answer is bool")

            case 9:
                print("\nQ9. Which operator is used for exponent?")
                print("1. *")
                print("2. //")
                print("3. **")
                print("4. %")

                ans = int(input("Enter Your Answer : "))
                if ans == 3:
                    print("Correct Answer")
                    score += 1
                else:
                    print("Wrong Answer")
                    print("Correct Answer is **")

            case 10:
                print("\nQ10. Which keyword is used to exit a loop?")
                print("1. stop")
                print("2. break")
                print("3. end")
                print("4. quit")

                ans = int(input("Enter Your Answer : "))
                if ans == 2:
                    print("Correct Answer")
                    score += 1
                else:
                    print("Wrong Answer")
                    print("Correct Answer is break")

        question += 1

    print("\n================================")
    print("          RESULT")
    print("================================")
    print("Your Score =", score, "/10")

    if score == 10:
        print("Excellent")
    elif score >= 8:
        print("Very Good")
    elif score >= 5:
        print("Good")
    else:
        print("Better Luck Next Time")

    print("\n1. Play Again")
    print("2. Exit")

    choice = int(input("Enter Choice : "))

    match choice:
        case 1:
            continue
        case 2:
            print("Thank You For Playing")
            break
        case _:
            print("Invalid Choice")
            break