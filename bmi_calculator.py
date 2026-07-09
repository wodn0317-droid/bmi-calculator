def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("0보다 큰 값을 입력해주세요.")
                continue
            return value
        except ValueError:
            print("숫자로 입력해주세요.")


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


def main():
    print("=== BMI 계산기 ===")
    height_cm = get_positive_float("키를 입력하세요 (cm): ")
    weight_kg = get_positive_float("몸무게를 입력하세요 (kg): ")

    bmi = calculate_bmi(height_cm, weight_kg)
    category = classify_bmi(bmi)

    print(f"\nBMI: {bmi:.2f}")
    print(f"분류: {category}")


if __name__ == "__main__":
    main()
