grades_list = []

def gradeToNumber(letter):
    letter = letter.upper()
    if letter == 'A':
        return 4.0
    elif letter == 'A-':
        return 3.7
    elif letter == 'B+':
        return  3.3
    elif letter == 'B':
        return 3.0
    elif letter == 'B-':
        return 2.7
    elif letter == 'C+':
        return 2.3
    elif letter == 'C':
        return 2.0
    elif letter == 'C-':
        return 1.7
    elif letter == 'D+':
        return 1.3 
    elif letter == 'D': 
        return 1.0
    else:
        return 0.0
    #return grades.get(Letter.upper(), 0.0)

def numberToGrade(score):
    if score >= 4.0:
        return 'A'
    elif score >= 3.7:
        return 'A-'
    elif score >= 3.3:
        return  'B+'
    elif score >= 3.0:
        return 'B'
    elif score >= 2.7:
        return 'B-'
    elif score >= 2.3:
        return 'C+'
    elif score >= 2.0:
        return 'C'
    elif score >= 1.7:
        return 'C-'
    elif score >= 1.3:
        return 'D+' 
    elif score >= 1.0: 
        return 'D'
    else:
        return 'F'
def apply_curve(num):
    if (num <3.0):
        return num +0.25
    else:
       return num