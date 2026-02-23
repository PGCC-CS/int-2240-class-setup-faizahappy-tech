def calculateAverage(score1, score2, score3):  # usage
# Returns the average of three scores (float rounded to 2 decimal places)
    average = (score1 + score2 + score3) / 3
    return round(average, 2)

def getLetterGrade(average):  # usage
#Returns the letter grade based on this scale.
    if average >= 90:
        return "A"
    elif 80 <= average < 90:
        return "B"
    elif 70 <= average < 80:
        return "C"
    elif 60 <= average < 70:
        return "D"
    else:
        return "F"

def getAcademicStanding(letter):  # usage
# Returns the student's standing.
    if letter == "A":
        return "Excellent"
    elif letter == "B":
        return "Good"
    elif letter == "C":
        return "Satisfactory"
    elif letter == "D":
        return "Needs Improvement"
    else:
        return "Failing"

def main():  # usage
# Prompt the  user for three test scores
    score1 = float(input("Enter first test score: "))
    score2 = float(input("Enter second test score: "))
    score3 = float(input("Enter third test score: "))

# Validate scores are between 0 and 100
def main():
    score1 = float(input("Enter first test score: "))
    score2 = float(input("Enter second test score: "))
    score3 = float(input("Enter third test score: "))

#Validate that all scores are between 0 and 100
    if (0 <= score1 <= 100) and (0 <= score2 <= 100) and (0 <= score3 <= 100):
        average = calculateAverage(score1, score2, score3)
        letter = getLetterGrade(average)
        standing = getAcademicStanding(letter)

# Display Average score, Letter grade, and Academic standing.
        print(" Average score:", average)
        print(" Letter grade:", letter)
        print(" Academic Standing:", standing)



main()