#main
#grade_compute.py
import grade_compute as gc
def main():
    grades_list = []
    raw_grades_list =[]
    #collect all grades at one
    raw_input = input("enter 4 grades separated by $: ")
    #split by $ and clean up spaces
    raw_grades_list = raw_input.split('$')
    raw_grades_list = [grade.strip().upper()for grade in raw_grades_list]
    if len(raw_grades_list) != 4:
        print("Error: You must enter exactly 4 grades separated by $.")
        return 
    #CONVERTS LETTERS TO NUMBERS HERE
    for letter in raw_grades_list:
        number = gc.gradeToNumber(letter)
        grades_list.append(number)
    raw_grades_str =", ".join(raw_grades_list)
    #SORT NUMERIC GRADE TO FIND THE LOWEST 
    grades_list.sort()
    # conver the dropped num back to a letter for display
    dropped_num = grades_list.pop(0)
    dropped_letter= gc.numberToGrade(dropped_num)
    #calculate avg
    raw_avg=sum(grades_list) / len(grades_list)
    final_avg = gc.apply_curve(raw_avg)
    #get the letterr for the final avg
    final_letter = gc.numberToGrade(final_avg)
    # Create the ASCII Box (40 characters wide)
    print("-" * 40)
    print(f"| {'GRADE REPORT SUMMARY':^36} |")
    print("-" * 40)
    print(f"| Grades Entered: {raw_grades_str:<21} |")
    print(f"| Lowest Grade Dropped: {dropped_letter:<15} |")
    print(f"| Calculated Average: {final_avg:<17.2f} |")
    print(f"| Final Letter Grade: {final_letter:<17} |")
    print("-" * 40)

    print(f"The average after dropping the lowest is: {final_avg:.2f}")
if __name__ == "__main__":
    main()
    

