def get_grade(score):
    if score <0 or score >100:
        return "yanlis bal "
    elif score >=91:
        return "A"
    elif score >=81:
        return "B"
    elif score>=71:
        return "C"
    elif score >=61:
        return "D"
    elif score >=51:
        return "E"
    else:
        return"F"

def make_report(student):
    report={}
    for name ,score in student.items():
        report[name]=get_grade(score)
    return report 
students ={
    "aysel":95,
    "murad":72,
    "elvin":48
}    
print (make_report(students))