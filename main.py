import tkinter as tk

def clear_window():
    for widget in root.winfo_children():
        widget.destroy()

def select_meal(meal):
    clear_window()
    tk.Label(root, text = f"Wybrałeś: {meal}", font=("Arial", 16, "bold")).pack(pady=40)
    tk.Label(root, text = "Kolejny krok", font=("Arial", 11),).pack(pady=10)

def show_first_question(meals):
    clear_window()
    tk.Label(root, text = "Na jaki posiłek masz ochotę?", font=("Arial", 16, "bold"),).pack(pady=25)
    for meal in meals:
        tk.Button(
            root,
            text = meal,
            font = ("Arial", 11),
            width=18,
            command = lambda m=meal: select_meal(m)
        ).pack(pady=4)

def show_start_screen():
    clear_window()
    tk.Label(root, text="What to Eat", font=("Arial", 20, "bold")).pack(pady=30)
    tk.Label(
        root,
        text="Nie wiesz, co dzisiaj zjeść?\nOdpowiedz na kilka krótkich pytań!",
        font=("Arial", 11),
    ).pack(pady=10)
    tk.Button(
        root,
        text="Rozpocznij quiz",
        font=("Arial", 12, "bold"),
        padx=20,
        pady=10,
        command=show_first_question,
    ).pack(pady=20)

#Konfiguracja głównego okna
root = tk.Tk()
root.title("What to eat")
root.geometry("450x300")

show_start_screen()

#meals = ["Śniadanie", "Obiad", "Kolacja"]

root.mainloop()