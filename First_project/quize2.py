# ==============================================================================
#                          TECH AND GENERAL QUIZ
# ==============================================================================
# DEVLOPER: RISHU CHAUHAN
# RULES: IF-ELSE, MATCH-CASE, AND LOOPS ONLY
# TOTAL QUESTIONS: 15 (3 Tech, 3 Geography, 3 Logic, 3 Funny, 3 Country)
# ==============================================================================

print("=" * 65)
print("                       TECH AND GENERAL QUIZ                         ")
print("=" * 65)

# Candidate Registration
player_name = input("\nPlease enter your full candidate name: ").strip()

print("\n" + "*" * 55)
print(f" SYSTEM REGISTRATION VERIFIED: Welcome, {player_name}!")
print("*" * 55)
print("👉 EXAMINATION PROTOCOLS & RULES:")
print("1. Total Questions: 15 (Divided into 5 Specialized Categories)")
print("2. Correct Answer: Adds +10 Points to your final evaluation.")
print("3. Incorrect Answer: Deducts -5 Points (Negative Marking applied).")
print("4. Evaluation Lifelines: You have exactly 3 Lives.")
print("5. Termination: The system terminates instantly if Lives reach 0.")
print("*" * 55 + "\n")

initiate_quiz = input("Do you wish to start the quize? (yes/no): ").lower()

if initiate_quiz != "yes":
    print("\n[SYSTEM INFO] Quize canclled  by the candidate. Session ended.")
else:
    score = 0
    lives = 3
    current_question = 1

    while lives > 0 and current_question <= 15:
        print("\n" + "||" + "=" * 60 + "||")
        print(f"|| STATUS | Q: {current_question}/15 | Current Score: {score} | Remaining Lives: {lives} ||")
        print("||" + "=" * 60 + "||")
        
        # Segmenting questions category-wise for professional structural output
        if current_question <= 3:
            print(" CATEGORY: ADVANCED COMPUTER SCIENCE & TECHNOLOGY")
        elif current_question <= 6:
            print(" CATEGORY: PHYSICAL & GLOBAL GEOGRAPHY")
        elif current_question <= 9:
            print(" CATEGORY: LOGICAL REASONING & RIDDLES")
        elif current_question <= 12:
            print(" CATEGORY: TRICKY & WITTY QUESTIONS")
        else:
            print(" CATEGORY: INTERNATIONAL COUNTRIES & GLOBAL AFFAIRS")
        print("-" * 64)

        # Match-Case block handling the 15 specific advanced questions
        match current_question:
            # --- TECH CATEGORY (Difficult) ---
            case 1:
                print("Q1. Which of the following data structures operates on a strict Last-In-First-Out (LIFO) mechanism?")
                print("    A. Queue")
                print("    B. Array")
                print("    C. Stack")
                print("    D. Linked List")
                correct_answer = "C"
            case 2:
                print("Q2. What is the time complexity of searching an element in a perfectly balanced Binary Search Tree (BST)?")
                print("    A. O(1)")
                print("    B. O(n)")
                print("    C. O(n log n)")
                print("    D. O(log n)")
                correct_answer = "D"
            case 3:
                print("Q3. In networking, which protocol is primarily responsible for dynamically assigning IP addresses to devices?")
                print("    A. DHCP")
                print("    B. HTTP")
                print("    C. DNS")
                print("    D. SMTP")
                correct_answer = "A"

           
            case 4:
                print("Q4. Which of the following is the deepest known point in the Earth's oceans?")
                print("    A. Java Trench")
                print("    B. Mariana Trench (Challenger Deep)")
                print("    C. Puerto Rico Trench")
                print("    D. Sunda Trench")
                correct_answer = "B"
            case 5:
                print("Q5. Which African river crosses the Equator exactly two times during its course?")
                print("    A. Nile River")
                print("    B. Congo River")
                print("    C. Niger River")
                print("    D. Zambezi River")
                correct_answer = "B"
            case 6:
                print("Q6. What is the capital city of Australia?")
                print("    A. Sydney")
                print("    B. Melbourne")
                print("    C. Canberra")
                print("    D. Brisbane")
                correct_answer = "C"

            
            case 7:
                print("Q7. If a doctor gives you 3 pills and tells you to take one every half hour, how long will they last?")
                print("    A. 1 Hour")
                print("    B. 1.5 Hours")
                print("    C. 2 Hours")
                print("    D. 30 Minutes")
                correct_answer = "A"
            case 8:
                print("Q8. A man pushes his car to a hotel and tells the owner he's bankrupt. Why?")
                print("    A. He was playing Monopoly")
                print("    B. His real car broke down")
                print("    C. He lost his wallet on the way")
                print("    D. He was a valet driver")
                correct_answer = "A"
            case 9:
                print("Q9. I speak without a mouth and hear without ears. I have no body, but I come alive with wind. What am I?")
                print("    A. A Kite")
                print("    B. An Echo")
                print("    C. A Cloud")
                print("    D. A Shadow")
                correct_answer = "B"

            case 10:
                print("Q10. Imagine you are swimming in a sea and suddenly 10 hungry sharks surround you. How do you survive?")
                print("    A. Swim as fast as possible")
                print("    B. Stop imagining")
                print("    C. Fight the leader shark")
                print("    D. Play dead in the water")
                correct_answer = "B"
            case 11:
                print("Q11. What has keys but cannot open any single physical lock?")
                print("    A. A Map")
                print("    B. A Piano")
                print("    C. A Password Manager")
                print("    D. A Keyholder")
                correct_answer = "B"
            case 12:
                print("Q12. What goes up but never ever comes back down?")
                print("    A. A Rocket")
                print("    B. Your Age")
                print("    C. Hot Air Balloon")
                print("    D. Price of Petrol")
                correct_answer = "B"
     
            case 13:
                print("Q13. Which European country is geographically shaped like a boot?")
                print("    A. France")
                print("    B. Spain")
                print("    C. Italy")
                print("    D. Greece")
                correct_answer = "C"
            case 14:
                print("Q14. Which country is entirely surrounded by South Africa, making it an enclaved nation?")
                print("    A. Lesotho")
                print("    B. Swaziland")
                print("    C. Namibia")
                print("    D. Botswana")
                correct_answer = "A"
            case 15:
                print("Q15. Which country is known as the 'Land of the Rising Sun'?")
                print("    A. China")
                print("    B. South Korea")
                print("    C. Japan")
                print("    D. Thailand")
                correct_answer = "C"

        
        user_answer = input("\nYour selected option (A, B, C, or D): ").strip().upper()

        
        while user_answer not in ["A", "B", "C", "D"]:
            print("[INPUT ERROR] Invalid entry! Kindly restrict your input to A, B, C, or D.")
            user_answer = input("Your selected option (A, B, C, or D): ").strip().upper()

        
        if user_answer == correct_answer:
            print("\n[✓] VERDICT: CORRECT. +10 Points credited to your profile.")
            score = score + 10
        else:
            print(f"\n[✗] VERDICT: INCORRECT. The accurate response option was: {correct_answer}")
            score = score - 5
            lives = lives - 1
            print(f"[CRITICAL ALERT] 1 Evaluation Life deducted. Remaining Lives: {lives}")

        print("=" * 64)
        
        
        current_question = current_question + 1

    print("\n" + "=" * 65)
    print("                     OFFICIAL ASSESSMENT REPORT                      ")
    print("=" * 65)
    
    if lives == 0:
        print(f"CANDIDATE NAME     : {player_name}")
        print(f"EXAMINATION STATUS : DISQUALIFIED")
        print(f"TERMINATION REASON : All evaluation lifelines were completely exhausted.")
    else:
        print(f"CANDIDATE NAME     : {player_name}")
        print(f"EXAMINATION STATUS : COMPLETED")
        print(f"TERMINATION REASON : All sequential sections successfully attempted.")

    print(f"FINAL SCORE ACCRUED: {score} Points")
    print("-" * 65)
    
    # Standard Performance Benchmarking
    print("PERFORMANCE BENCHMARK GRADE:")
    if score >= 120:
        print("🏆 GRADE A+ (EXCELLENT): Demonstrated exceptional analytical and technical knowledge.")
    elif score >= 70:
        print("🏆 GRADE A  (SATISFACTORY): Good conceptual awareness across multiple segments.")
    elif score >= 30:
        print("🏆 GRADE B  (AVERAGE): Fair performance. Suggesting deeper analysis of fundamentals.")
    else:
        print("🏆 GRADE C  (NEEDS IMPROVEMENT): Results are below standard. Structural review highly advised.")
        
    print("=" * 65)
    print("      Thank you for participating. Evaluation session closed.        ")
    print("=" * 65) 