import matplotlib.pyplot as plt
data = [180, 420, 250, 210,80]
subjects = ["Python", "Java", "JavaScript", "C#","PHP"]


def draw_bar_graph():
    plt.bar(subjects, data)
    plt.title("Northern City Enrolled Students 2023")
    plt.ylabel('No of Students')
    plt.xlabel('Subjects')
    plt.show()

def draw_barh_graph():
    sorted_data=data.sort()
    plt.barh( subjects,data,data=sorted_data)
    plt.title("Northern City Enrolled Students 2023")
    plt.xlabel('No of Students')
    plt.ylabel('Subjects')
    plt.show()

def draw_pie_graph():
    myexplode = [0.2, 0, 0, 0, 0]
    plt.pie(data,labels=subjects,explode=myexplode)
    plt.title("Northern City Enrolled Students 2023")
    plt.legend(subjects)

    plt.show()

def exit_program():
    pass

def draw_line_graph():
    plt.plot(subjects,data)
    plt.title("Northern City Enrolled Students 2023")
    plt.ylabel('No of Students')
    plt.xlabel('Subjects')
    plt.show()


def get_choice():
    return int(input('Enter choice:'))
def main_menu():
    print('     Matplotlib Practice        ')
    print(' -------------------------------')
    print('          Main MENU            ')
    print('--------------------------------')
    print('[1] Draw Line Graph     ')
    print('[2] Draw Vertical Bar Graph')
    print('[3] Draw Horizontal Bar Graph')
    print('[4] Draw Pie Graph      ')
    print('------------------------------')
    print('[5] Exit Program            ')
    print('-----------------------------')

def main():
    loop=1
    while loop:
        main_menu()
        ch=get_choice()

        if ch==1:
            draw_line_graph()
        elif ch==2:
            draw_bar_graph()
        elif ch==3:
            draw_barh_graph()
        elif ch==4:
            draw_pie_graph()
        elif ch==5:
            exit_program()
        else:
            print('invalid choice...')





if __name__=='__main__':
    main()