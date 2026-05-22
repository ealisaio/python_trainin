def calculate_total(marks):
    return sum(marks)
def calculate_average(marks):
    return sum(marks)/len(marks)
def grade(marks):
    avg = calculate_average(marks)
    if avg >=80:
        return "A"
    elif avg>=60:
        return "B"
    elif avg>=40:
        return "C"
    else:
        return "F"