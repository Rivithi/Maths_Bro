import random
import datetime

def generate_question(mode):
    """Generate a question based on the game mode."""
    if mode == "demo":
        operators = ["+"]
        range_min, range_max = 0, 5
        num_questions = 3
    elif mode == "easy":
        operators = ["+", "-"]
        range_min, range_max = 0, 10
        num_questions = 5
    elif mode == "medium":
        operators = ["+", "-"]
        range_min, range_max = 0, 10
        num_questions = 10
    elif mode == "hard":
        operators = ["+", "-", "*"]
        range_min, range_max = 0, 20
        num_questions = 10
    else:
        print("Invalid mode selected.")
        return None

    questions = []
    for _ in range(num_questions):
        operand1 = random.randint(range_min, range_max)
        operand2 = random.randint(range_min, range_max)
        operator = random.choice(operators)
        question = f"{operand1} {operator} {operand2}"
        answer = eval(question)  # Calculate the answer
        questions.append((question, answer))
    return questions

def play_game(mode):
    """Play a single game session."""
    questions = generate_question(mode)
    if questions is None:
        return None, None, None

    correct_count = 0
    results = []
    for question, answer in questions:
        user_answer = input(f"What is {question}? ")
        try:
            user_answer = int(user_answer)
            correct = (user_answer == answer)
            if correct:
                print("Correct!")
                correct_count += 1
            else:
                print(f"Incorrect! The correct answer was {answer}.")
            results.append((question, user_answer, answer, correct))
        except ValueError:
            print("Invalid input. Please enter an integer.")
    
    score_percentage = (correct_count / len(questions)) * 100
    print(f"\nYou got {correct_count} out of {len(questions)} correct.")
    print(f"Score: {score_percentage:.2f}%\n")
    return results, correct_count, score_percentage

def save_session(mode, results, correct_count, score_percentage):
    """Save the session results to a text file."""
    timestamp = datetime.datetime.now()
    date_str = timestamp.strftime("%Y%m%d")
    time_str = timestamp.strftime("%H%M")
    random_suffix = random.randint(100, 999)
    filename = f"{date_str}_{time_str}_{random_suffix}.txt"

    with open(filename, "w") as file:
        file.write(f"Game Mode: {mode.capitalize()}\n")
        file.write(f"Date: {timestamp.strftime('%Y-%m-%d')}\n")
        file.write(f"Time: {timestamp.strftime('%H:%M:%S')}\n")
        file.write(f"Total Questions: {len(results)}\n")
        file.write(f"Correct Answers: {correct_count}\n")
        file.write(f"Score Percentage: {score_percentage:.2f}%\n\n")
        file.write("Details of Each Question:\n")
        for question, user_answer, correct_answer, correct in results:
            status = "Correct" if correct else "Incorrect"
            file.write(f"Question: {question}\n")
            file.write(f"Your Answer: {user_answer}\n")
            file.write(f"Correct Answer: {correct_answer}\n")
            file.write(f"Status: {status}\n\n")
    print(f"Results saved in {filename}")

def save_session_html(session_number, session_data, total_correct, total_questions, mode):
    """Save the game session results to an HTML file."""
    timestamp = datetime.datetime.now()
    date_str = timestamp.strftime("%Y%m%d")
    time_str = timestamp.strftime("%H%M")
    random_suffix = random.randint(100, 999)
    filename = f"{date_str}_{time_str}_{random_suffix}.html"

    with open(filename, 'w', encoding='utf-8') as html_file:
        html_file.write("<!DOCTYPE html>\n<html>\n<head>\n")
        html_file.write("<title>MathsBro Game Results</title>\n")
        html_file.write("<style>\n")
        html_file.write("body { font-family: Arial, sans-serif; margin: 20px; }\n")
        html_file.write("table { width: 100%; border-collapse: collapse; margin-top: 20px; }\n")
        html_file.write("table, th, td { border: 1px solid black; }\n")
        html_file.write("th, td { padding: 10px; text-align: center; }\n")
        html_file.write("th { background-color: #f2f2f2; }\n")
        html_file.write("</style>\n</head>\n<body>\n")
        html_file.write("<h1>MathsBro Game Results</h1>\n")
        html_file.write(f"<p><b>Date:</b> {timestamp.strftime('%Y-%m-%d')}</p>\n")
        html_file.write(f"<p><b>Time:</b> {timestamp.strftime('%H:%M')}</p>\n")
        html_file.write(f"<p><b>Session Number:</b> {session_number}</p>\n")
        html_file.write(f"<p><b>Game Mode:</b> {mode.capitalize()}</p>\n")
        html_file.write("<table>\n")
        html_file.write("<tr><th>Question</th><th>Your Answer</th><th>Correct Answer</th><th>Status</th></tr>\n")
        for question, user_answer, correct_answer, correct in session_data:
            html_file.write("<tr>\n")
            html_file.write(f"<td>{question}</td>\n")
            html_file.write(f"<td>{user_answer}</td>\n")
            html_file.write(f"<td>{correct_answer}</td>\n")
            html_file.write(f"<td>{'Correct' if correct else 'Incorrect'}</td>\n")
            html_file.write("</tr>\n")
        html_file.write("</table>\n")
        html_file.write(f"<p><b>Total Questions:</b> {total_questions}</p>\n")
        html_file.write(f"<p><b>Correct Answers:</b> {total_correct}</p>\n")
        html_file.write(f"<p><b>Score:</b> {total_correct / total_questions * 100:.2f}%</p>\n")
        html_file.write("</body>\n</html>")
    print(f"Session saved as HTML to {filename}")

def main():
    print("Welcome to MathsBro! Type the mode: demo, easy, medium, hard.")
    mode = input("Select mode (demo, easy, medium, hard): ").strip().lower()
    if mode not in ["demo", "easy", "medium", "hard"]:
        print("Invalid mode selected.")
        return
    
    session_number = 1
    while True:
        results, correct_count, score_percentage = play_game(mode)
        if results:
            save_session(mode, results, correct_count, score_percentage)
            save_session_html(session_number, results, correct_count, len(results), mode)
        
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again != "yes":
            print("Thanks for playing MathsBro!")
            break
        session_number += 1

if __name__ == "__main__":
    main()
