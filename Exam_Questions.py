#Exam_Questions.py
import random #for randint 
class ExamQuestions:
    def __init__(self, questions_file):
        self .question_bank = questions_file
        
        # reads all the questions and answer from the file
        def load_questions(self):
            file = open(self.question_bank, 'r')
            lines = file.readlines()
            #close the file after reading
            file.close()

        # lists for answers and questions
            questions = []
            i = 0
            # @question follow it's answe in the nextline
            while i < len(lines):
                #question
                q = lines[i]
                #answer
                a = ""
                # every question ater i is answer
                if i + 1 < len(lines):
                    a = lines[i + 1]
                     # pair list
                    questions.append((q + a))
                    i += 2
                    return questions
                
                #function to make the final file
                def make_exam(self, num, out_file):
                    questions = self.load_questions()
                    #list of random questions
                    exam = []
                    #using randint for random pairs of question-answer
                    for i in range(num):
                        index = random.randint(0, len(questions) -1)
                        exam.append(questions[index])

                        #write to the output file
                        f = open(out_file, 'w')
                        for q, a in exam:
                            f.write(q)
                            f.write(a)
                            #new line between question
                            f.write('\n')
                            f.close()

            

            

