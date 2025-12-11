#importing class for module
from Exam_Questions import ExamQuestions
#greetings
print('Welcome to Professor assistant 1.0.')
#asking name
print('Please enter your name:')
name = input()
print('Hello Professor.', name, ' , I am here to help you to create exams from the Question bank.')
#askinf for the confirmation
print('Do you want me to help you to create an exam (Yes to proceed, No to quit the program)?')
choice = input()
# if user says no than program ends
if choice != 'Yes':
    print('Thank you professor', name, + '.', ' Have a nice day!')
else:
    # ask for the quetion bank file name
    print('Please enter the path to the question_bank:')
    question_bank = input()

    #creating object of the class
    eq = ExamQuestions(question_bank)
    #loading questions
    qlist = eq.load_questions()

    #check if questions are loaded
    if len(qlist) > 0:
        print('Questions loaded successfulliy')
    else:
        print('File does not exist')
        exit()

        #asking number if questions
        print('How many pairs of question_answer do you want in the exan?')
        num = int(input())
        #askingoutput file name
        print('Where do you want to save the exam?')
        out_file = input()

        #create the exam file
        eq.make_exam(num, out_file)
        print('Congratulations Professor', name, + '.', 'Your exam has been created successfully and saved to', out_file + '.')
        #asking if professor wahts to create another exam
        print('Do you want to create another exam (Yes to proceed, No to quit the program)?')
        again = input()
        if again == 'Yes':
            print('Run the program')
        else:
            print('Thank you professor', name,+'.', ' Have a nice day!')