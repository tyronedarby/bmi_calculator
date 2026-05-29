# Tkinter BMI Calculator

A clean, modern, and lightweight Desktop Graphical User Interface (GUI) application built with Python and Tkinter to calculate Body Mass Index (BMI). The application instantly calculates your BMI based on metric inputs (weight in kilograms and height in centimeters) and visually categorizes the result according to standard World Health Organization (WHO) metrics.

## 📺 Preview 
---
<img width="347" height="453" alt="Screenshot 2026-05-29 at 9 59 03 AM" src="https://github.com/user-attachments/assets/e6743ccc-a341-40a6-a037-cfd1033e661d" />
--

## 🚀 Features

* **Instant Calculation:** Calculates BMI instantly with a single click.
* **Visual Status Indicator:** Dynamic text colors change depending on your health category (Blue for Underweight, Green for Normal, Orange for Overweight, Red for Obesity).
* **Robust Validation:** Error-handling popups prevent crashes caused by empty fields, symbols, text inputs, or zero values.
* **Responsive Control:** A dedicated "Clear" button resets the application for new inputs seamlessly.
* **Zero Dependencies:** Built entirely using Python's standard library (`tkinter`), requiring no external installations.

---

## 📊 BMI Classification System

The application evaluates health ranges according to the following metrics:

| BMI Range | Health Category | Indicator Color |
| :--- | :--- | :--- |
| **Below 18.5** | Underweight | 🔵 Blue |
| **18.5 – 24.9** | Normal weight | 🟢 Green |
| **25.0 – 29.9** | Overweight | 🟠 Orange |
| **30.0 and Above** | Obesity | 🔴 Red |

---

## 🛠️ Installation & Usage

### Prerequisites
Make sure you have **Python 3.x** installed on your machine. Tkinter comes bundled with standard Python installations on Windows and macOS.

> **Note for Linux users:** If Tkinter isn't pre-installed, you can install it using your package manager:
> ```bash
> sudo apt-get install python3-tk
> ```

### Running the Application

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR-USERNAME/tkinter-bmi-calculator.git](https://github.com/YOUR-USERNAME/tkinter-bmi-calculator.git)
   cd tkinter-bmi-calculator
