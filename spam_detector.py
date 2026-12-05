import tkinter as tk
from tkinter import messagebox
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# 1. Training Data (Sample Spam & Not Spam emails)
emails = [
    "Congratulations! You won a free iPhone. Click here to claim now!",
    "URGENT: Your bank account is suspended. Verify your password immediately.",
    "Win $1000 cash prize! Limited time offer, reply YES now.",
    "Free entry in 2 a weekly competition to win FA Cup tickets!",
    "Get cheap loans approved in 5 minutes! No credit check required.",
    "Claim your free lottery reward today by clicking this link.",
    "Exclusive deal! 90% discount on luxury watches. Buy now!",
    "You have been selected for a free gift card. Act fast!",
    "Hi, are we still meeting for lunch tomorrow at 1 PM?",
    "Please find attached the project report for Monday's review.",
    "Hey, can you send me the notes from today's Cyber Security class?",
    "Mom called and asked you to buy groceries on your way home.",
    "The team meeting has been rescheduled to 3 PM.",
    "Happy Birthday! Wishing you a great year ahead.",
    "Thank you for submitting your assignment on time.",
    "Let's catch up this weekend for coffee."
]

# 1 = SPAM, 0 = NOT SPAM
labels = [1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0]

# 2. Text-a numbers-aa mathi ML Model-a train panrom
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(emails)

model = MultinomialNB()
model.fit(X, labels)

# 3. Prediction function
def check_spam():
    email_text = text_box.get("1.0", tk.END).strip()
    if not email_text:
        messagebox.showwarning("Empty Input", "Please enter an email message to check!")
        return

    email_vector = vectorizer.transform([email_text])
    prediction = model.predict(email_vector)[0]

    if prediction == 1:
        result_label.config(text="Result: SPAM EMAIL 🚨", fg="red")
    else:
        result_label.config(text="Result: NOT SPAM (Safe) ✅", fg="green")

# 4. Simple User Interface (GUI)
window = tk.Tk()
window.title("Spam Email Detector")
window.geometry("500x380")
window.config(bg="#f0f4f8")

title_label = tk.Label(window, text="Spam Email Detector", font=("Arial", 18, "bold"), bg="#f0f4f8", fg="#1e293b")
title_label.pack(pady=15)

instruction_label = tk.Label(window, text="Paste or type your email message below:", font=("Arial", 11), bg="#f0f4f8")
instruction_label.pack()

text_box = tk.Text(window, height=8, width=52, font=("Arial", 10))
text_box.pack(pady=10)

check_button = tk.Button(window, text="Check Email", command=check_spam, font=("Arial", 12, "bold"), bg="#2563eb", fg="white", padx=15, pady=5)
check_button.pack(pady=10)

result_label = tk.Label(window, text="Result: Waiting for input...", font=("Arial", 14, "bold"), bg="#f0f4f8", fg="#334155")
result_label.pack(pady=15)

window.mainloop()