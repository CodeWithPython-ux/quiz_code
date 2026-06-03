score = 0

print("Welcome to Python Quiz")

print("\nQ1. Capital of India?")
print("a. Mumbai")
print("b. Delhi")
print("c. Chennai")
print("d. Kolkata")

answer = input("Enter your answer: ")

if answer == "b":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

print("\nQ2. Which language are we learning?")
print("a. Java")
print("b. C++")
print("c. Python")
print("d. JavaScript")

answer = input("Enter your answer: ")

if answer == "c":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

print("\nQ3. 5 + 5 = ?")
print("a. 8")
print("b. 9")
print("c. 10")
print("d. 11")

answer = input("Enter your answer: ")

if answer == "c":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

print("\n===== RESULT =====")
print("Score =", score, "/ 3")

percentage = (score / 3) * 100

print("Percentage =", percentage, "%")