import tkinter as tk
from tkinter import messagebox


# ----------------- LOGIC FUNCTIONS -----------------

def calculate_bmi():
    try:
        # Retrieve user input and convert to floats
        weight = float(weight_entry.get())
        height_cm = float(height_entry.get())

        # Validate inputs are above zero
        if weight <= 0 or height_cm <= 0:
            messagebox.showerror("Input Error", "Weight and height must be greater than zero.")
            return

        # Formula: BMI = weight (kg) / [height (m)]^2
        height_m = height_cm / 100
        bmi = weight / (height_m ** 2)

        # Determine the BMI Category based on standard WHO ranges
        if bmi < 18.5:
            category = "Underweight"
            color = "#3182ce"  # Blue
        elif 18.5 <= bmi < 25.0:
            category = "Normal weight"
            color = "#38a169"  # Green
        elif 25.0 <= bmi < 30.0:
            category = "Overweight"
            color = "#dd6b20"  # Orange
        else:
            category = "Obesity"
            color = "#e53e3e"  # Red

        # Update the UI with the results
        result_label.config(
            text=f"Your BMI: {bmi:.2f}\nCategory: {category}",
            fg=color
        )

    except ValueError:
        # Triggered if text or blank spaces are entered instead of numbers
        messagebox.showerror("Input Error", "Please enter valid numeric values for weight and height.")


def clear_fields():
    """Clears all input entries and resets the result display."""
    weight_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)
    result_label.config(text="", fg="black")


# ----------------- UI SETUP -----------------

# Create main window application
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("350x420")
root.config(bg="#f7fafc")
root.resizable(False, False)

# Title Header
title_label = tk.Label(root, text="BMI Calculator", font=("Arial", 18, "bold"), bg="#f7fafc", fg="#2d3748")
title_label.pack(pady=15)

# Input Frame
frame = tk.Frame(root, bg="#f7fafc")
frame.pack(pady=10)

# Weight Entry (kg)
weight_label = tk.Label(frame, text="Weight (kg):", font=("Arial", 11), bg="#f7fafc", fg="#4a5568")
weight_label.grid(row=0, column=0, sticky="w", padx=10, pady=8)
weight_entry = tk.Entry(frame, font=("Arial", 11), width=15)
weight_entry.grid(row=0, column=1, padx=10, pady=8)

# Height Entry (cm)
height_label = tk.Label(frame, text="Height (cm):", font=("Arial", 11), bg="#f7fafc", fg="#4a5568")
height_label.grid(row=1, column=0, sticky="w", padx=10, pady=8)
height_entry = tk.Entry(frame, font=("Arial", 11), width=15)
height_entry.grid(row=1, column=1, padx=10, pady=8)

# Buttons
btn_calculate = tk.Button(root, text="Calculate BMI", font=("Arial", 11, "bold"), bg="#4299e1", fg="white",
                          padx=20, pady=5, command=calculate_bmi, cursor="hand2")
btn_calculate.pack(pady=15)

btn_clear = tk.Button(root, text="Clear", font=("Arial", 10), bg="#e2e8f0", fg="#4a5568",
                      padx=10, command=clear_fields, cursor="hand2")
btn_clear.pack()

# Separator Line
separator = tk.Frame(root, height=2, bd=1, relief="sunken", bg="#e2e8f0")
separator.pack(fill="x", padx=30, pady=15)

# Results Display
result_label = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#f7fafc")
result_label.pack(pady=10)

# Start the application loop
root.mainloop()