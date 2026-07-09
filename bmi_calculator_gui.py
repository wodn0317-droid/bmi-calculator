import tkinter as tk
from tkinter import messagebox


def calculate_bmi(height_cm, weight_kg):
    height_m = height_cm / 100
    return weight_kg / (height_m ** 2)


def classify_bmi(bmi):
    if bmi < 18.5:
        return "저체중"
    elif bmi < 23:
        return "정상"
    elif bmi < 25:
        return "과체중"
    elif bmi < 30:
        return "비만"
    else:
        return "고도비만"


def weight_ranges(height_cm):
    height_m = height_cm / 100
    h2 = height_m ** 2
    return {
        "저체중": (None, 18.5 * h2),
        "정상": (18.5 * h2, 23 * h2),
        "과체중": (23 * h2, 25 * h2),
        "비만": (25 * h2, 30 * h2),
        "고도비만": (30 * h2, None),
    }


def on_calculate():
    try:
        height_cm = float(height_entry.get())
        weight_kg = float(weight_entry.get())
        if height_cm <= 0 or weight_kg <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("입력 오류", "키와 몸무게에 0보다 큰 숫자를 입력해주세요.")
        return

    bmi = calculate_bmi(height_cm, weight_kg)
    category = classify_bmi(bmi)

    result_text = f"BMI: {bmi:.2f}\n분류: {category}\n\n키 {height_cm:.0f}cm 기준 체중 범위\n"
    for name, (low, high) in weight_ranges(height_cm).items():
        marker = " ◀ 현재" if name == category else ""
        if low is None:
            line = f"{name}: {high:.1f}kg 미만"
        elif high is None:
            line = f"{name}: {low:.1f}kg 이상"
        else:
            line = f"{name}: {low:.1f}kg ~ {high:.1f}kg"
        result_text += line + marker + "\n"

    result_label.config(text=result_text.strip())


root = tk.Tk()
root.title("BMI 계산기")
root.geometry("320x400")
root.resizable(False, False)

tk.Label(root, text="키 (cm)").pack(pady=(20, 0))
height_entry = tk.Entry(root)
height_entry.pack()

tk.Label(root, text="몸무게 (kg)").pack(pady=(10, 0))
weight_entry = tk.Entry(root)
weight_entry.pack()

tk.Button(root, text="계산하기", command=on_calculate).pack(pady=15)

result_label = tk.Label(root, text="", font=("Arial", 11), justify="left")
result_label.pack(pady=(0, 10))

root.mainloop()
