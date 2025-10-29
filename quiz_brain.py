class QuizBrain:
    def __init__(self,q_list):
        self.q_list=q_list
        self.question_number=0
        self.score=0
    def still_has_question(self):
        if self.question_number<len(self.q_list):
            return True
        False
    def next_question(self):
        question=self.q_list[self.question_number]
        self.question_number+=1
        answer=input(f'Question{self.question_number}! {question.text} answer True or False ')
        self.check_answer(answer,question.answer)
    def check_answer(self,user_answer,correct_answer):
        if user_answer==correct_answer:
            self.score+=1
            print('You are right!!!')
        else:
            print("Wrong))")
        print(f'answer----> {correct_answer}')
        print(f'{self.score}/{self.question_number}')


        