import tkinter as tk
from questions import QUESTIONS, START_QUESTION

# Odpowiedzi użytkownika i historia aktualnej ścieżki quizu
answers = {}
history = []

def clear_window():
    for widget in root.winfo_children():
        widget.destroy()

def show_screen(title, description=""):
    clear_window()
    tk.Label(
        root,
        text=title,
        font=("Arial", 16, "bold"),
        wraplength=540,
    ).pack(pady=(25, 10))
    if description:
        tk.Label(
            root,
            text=description,
            font=("Arial", 11),
            wraplength=540,
        ).pack(pady=5)

def show_start_screen():
    show_screen(
        "What to Eat",
        "Nie wiesz, co dzisiaj zjeść?\nOdpowiedz na kilka krótkich pytań!",
    )
    tk.Button(
        root,
        text="Rozpocznij quiz",
        font=("Arial", 12, "bold"),
        padx=20,
        pady=10,
        command=start_quiz,
    ).pack(pady=20)

def start_quiz():
    answers.clear()
    history.clear()
    show_question(START_QUESTION)

def save_answer(question_id, selected_answers):
    question = QUESTIONS[question_id]
    if question["type"] == "single":
        # Dla pojedynczego wyboru kolejne pytanie zależy od odpowiedzi.
        value = selected_answers[0]["value"]
        next_question = selected_answers[0]["next"]
    else:
        # Dla wielokrotnego wyboru zapisujemy listę wybranych wartości.
        value = [answer["value"] for answer in selected_answers]
        next_question = question["next"]
    answers[question["field"]] = value
    history.append((question_id, selected_answers))
    if next_question is None:
        show_result()
    else:
        show_question(next_question)

def go_back():
    if history:
        question_id, selected_answers = history.pop()
        # Usuwamy odpowiedź na pytanie, do którego wracamy.
        answers.pop(QUESTIONS[question_id]["field"], None)
        show_question(question_id, selected_answers)

def show_navigation():
    navigation = tk.Frame(root)
    navigation.pack(side="bottom", pady=15)
    tk.Button(
        navigation,
        text="Wstecz",
        font=("Arial", 11),
        command=go_back,
        state="normal" if history else "disabled",
    ).pack(side="left", padx=10)
    tk.Button(
        navigation,
        text="Od nowa",
        font=("Arial", 11),
        command=start_quiz,
    ).pack(side="left", padx=10)

def show_question(question_id, previous_answers=None):
    question = QUESTIONS[question_id]
    if previous_answers is None:
        previous_answers = []

    show_screen(question["text"], f"Pytanie {len(history) + 1}")
    show_navigation()

    if question["type"] == "single":
        # Każda odpowiedź jest oddzielnym przyciskiem.
        for answer in question["answers"]:
            tk.Button(
                root,
                text=answer["text"],
                font=("Arial", 11),
                width=34,
                relief="sunken" if answer in previous_answers else "raised",
                command=lambda a=answer: save_answer(question_id, [a]),
            ).pack(pady=4)
    elif question["type"] == "multiple":
        # Użytkownik może zaznaczyć kilka odpowiedzi jednocześnie.
        instruction = "Możesz zaznaczyć kilka odpowiedzi."
        if question.get("optional", False):
            instruction += " Możesz też pominąć to pytanie."
        tk.Label(
            root,
            text=instruction,
            font=("Arial", 10),
            wraplength=540,
        ).pack(pady=5)

        options = tk.Frame(root)
        options.pack(pady=10)
        variables = []

        for i, answer in enumerate(question["answers"]):
            variable = tk.BooleanVar(value=answer in previous_answers)
            variables.append(variable)
            tk.Checkbutton(
                options,
                text=answer["text"],
                variable=variable,
                font=("Arial", 11),
                wraplength=250,
                justify="left",
                anchor="w",
            ).grid(row=i // 2, column=i % 2, sticky="w", padx=8, pady=4)

        message = tk.Label(root, text="", fg="red", font=("Arial", 10))
        message.pack()

        def submit_multiple():
            selected = [
                answer
                for answer, variable in zip(question["answers"], variables)
                if variable.get()
            ]
            if not selected and not question.get("optional", False):
                message.config(text="Wybierz przynajmniej jedną odpowiedź.")
                return
            save_answer(question_id, selected)

        tk.Button(
            root,
            text="Dalej",
            font=("Arial", 11, "bold"),
            width=18,
            command=submit_multiple,
        ).pack(pady=8)


def show_result():
    # Tymczasowy ekran końcowy, do czasu dodania bazy przepisów.
    # Słownik answers zawiera dane potrzebne do rekomendacji.
    show_screen("Quiz zakończony!", "Twoje odpowiedzi:")
    show_navigation()

    summary_frame = tk.Frame(root)
    summary_frame.pack(fill="both", expand=True, padx=25, pady=10)
    summary = tk.Text(
        summary_frame,
        font=("Arial", 11),
        wrap="word",
        height=15,
    )
    scrollbar = tk.Scrollbar(summary_frame, command=summary.yview)
    summary.config(yscrollcommand=scrollbar.set)
    scrollbar.pack(side="right", fill="y")
    summary.pack(side="left", fill="both", expand=True)

    for question_id, selected_answers in history:
        question_text = QUESTIONS[question_id]["text"]
        answer_text = ", ".join(answer["text"] for answer in selected_answers)
        if not answer_text:
            answer_text = "Brak preferencji / pominięto"
        summary.insert("end", f"{question_text}\n{answer_text}\n\n")
    summary.config(state="disabled")

# Konfiguracja głównego okna
if __name__ == "__main__":
    root = tk.Tk()
    root.title("What to Eat")
    root.geometry("600x560")
    root.minsize(600, 560)

    show_start_screen()
    root.mainloop()
