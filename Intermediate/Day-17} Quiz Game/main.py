from question_model import Question
from data import data_2
from quiz_brain import QuizBrain

question_bank= []

for item in data_2["results"]:
    question_bank.append(Question(item["question"],item["correct_answer"]))

quizbrain_1 = QuizBrain(question_number=0 , question_list=question_bank, score=0)
max_number=quizbrain_1.still_has_question()

while quizbrain_1.still_has_question():
    quizbrain_1.next_question()

print("You have completed the quiz")
print(f"Your final score: {quizbrain_1.score}")


