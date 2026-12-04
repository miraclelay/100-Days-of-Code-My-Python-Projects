class QuizBrain:
    def __init__(self, question_number, question_list, score):
        self.question_number = 0
        self.question_list = question_list
        self.score=score

    def still_has_question(self):
        return self.question_number < len(self.question_list)

    def next_question(self):
        current_question = self.question_list[self.question_number]
        persons_answer=input(f"Q.{self.question_number}: {current_question.text} (True/False)")
        self.question_number+=1
        self.check_answer(persons_answer, current_question.answer,  self.score)

    def check_answer(self, persons_answer, correct_answer, score):
        if persons_answer.lower() == correct_answer.lower():
            self.score +=1
            print(f"It's correct! You have {self.score}/{self.question_number}point.")
        elif persons_answer.lower() != correct_answer.lower():
            print("Wrong!")
        print(f"Correct answer:{correct_answer}")










