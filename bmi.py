def calculate_bmi(weight, height):
    # BMI formula
    return weight / (height ** 2)


def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight", "You may need to gain some healthy weight."
    elif 18.5 <= bmi < 24.9:
        return "Normal weight", "Great! Your body weight is in a healthy range."
    elif 25 <= bmi < 29.9:
        return "Overweight", "You may need to exercise and manage your diet."
    else:
        return "Obese", "It is recommended to consult a healthcare professional."


def main():
    print("=== BMI Calculator ===")

    # Get user input
    gender = input("Enter your gender (Male/Female): ")
    
    try:
        height = float(input("Enter your height in meters (e.g., 1.75): "))
        weight = float(input("Enter your weight in kilograms (e.g., 70): "))
    except ValueError:
        print("Invalid input. Please enter numbers for height and weight.")
        return

    # Calculate BMI
    bmi = calculate_bmi(weight, height)
    category, message = bmi_category(bmi)

    # Display results
    print("\n=== Results ===")
    print(f"Gender: {gender}")
    print(f"Your BMI is: {bmi:.2f}")
    print(f"Health Category: {category}")
    print(f"Advice: {message}")


if __name__ == "__main__":
    main()