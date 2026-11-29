import urllib.request
import json

# 1. Temperature Converter
def temperature_converter():
    print("\n--- Temperature Converter ---")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")

    choice = input("Enter your choice: ")
    value = float(input("Enter temperature: "))

    if choice == "1":
        result = (value * 9/5) + 32
        print("Temperature in Fahrenheit:", result)

    elif choice == "2":
        result = (value - 32) * 5/9
        print("Temperature in Celsius:", result)

    else:
        print("Invalid Choice!")


# 2. Length Converter
def length_converter():
    print("\n--- Length Converter ---")
    print("1. Meter to Kilometer")
    print("2. Kilometer to Meter")
    print("3. Meter to Centimeter")
    print("4. Centimeter to Meter")

    choice = input("Enter your choice: ")
    value = float(input("Enter length: "))

    if choice == "1":
        print("Result:", value / 1000, "Kilometers")

    elif choice == "2":
        print("Result:", value * 1000, "Meters")

    elif choice == "3":
        print("Result:", value * 100, "Centimeters")

    elif choice == "4":
        print("Result:", value / 100, "Meters")

    else:
        print("Invalid Choice!")


# 3. Weight Converter
def weight_converter():
    print("\n--- Weight Converter ---")
    print("1. Kilogram to Gram")
    print("2. Gram to Kilogram")
    print("3. Kilogram to Pound")
    print("4. Pound to Kilogram")

    choice = input("Enter your choice: ")
    value = float(input("Enter weight: "))

    if choice == "1":
        print("Result:", value * 1000, "Grams")

    elif choice == "2":
        print("Result:", value / 1000, "Kilograms")

    elif choice == "3":
        print("Result:", value * 2.20462, "Pounds")

    elif choice == "4":
        print("Result:", value / 2.20462, "Kilograms")

    else:
        print("Invalid Choice!")


# 4. Currency Converter (API Based)
def currency_converter():
    print("\n--- Live Currency Converter ---")

    currencies = ["USD", "INR", "EUR", "GBP", "JPY"]

    print("Available currencies:")
    print(", ".join(currencies))

    base = input("Convert FROM: ").upper()
    target = input("Convert TO: ").upper()

    if base not in currencies or target not in currencies:
        print("Currency not supported!")
        return

    amount = float(input("Enter amount: "))

    try:
        url = f"https://open.er-api.com/v6/latest/{base}"

        request = urllib.request.Request(
            url,
            headers={"User-Agent": "PythonUnitConverter/1.0"}
        )

        with urllib.request.urlopen(request, timeout=10) as response:
            data = json.loads(response.read().decode())

        if data["result"] != "success":
            print("Unable to get exchange rates!")
            return

        rate = data["rates"][target]
        result = amount * rate

        print("\nExchange Rate:", rate)
        print("Converted Amount:", round(result, 2), target)
        print("Rate Last Updated:", data["time_last_update_utc"])

    except Exception as e:
        print("Internet/API Error:", e)


# Main Menu
def main():
    while True:
        print("\n================================")
        print("       UNIT CONVERTER")
        print("================================")
        print("1. Temperature Converter")
        print("2. Length Converter")
        print("3. Weight Converter")
        print("4. Currency Converter")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            temperature_converter()

        elif choice == "2":
            length_converter()

        elif choice == "3":
            weight_converter()

        elif choice == "4":
            currency_converter()

        elif choice == "5":
            print("Thank you for using Unit Converter!")
            break

        else:
            print("Invalid Choice! Try Again.")


# Start Program
main()