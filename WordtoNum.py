def word_to_num(text):
    units = {
        "zero": 0, "one": 1, "two": 2, "three": 3,
        "four": 4, "five": 5, "six": 6, "seven": 7,
        "eight": 8, "nine": 9, "ten": 10,
        "eleven": 11, "twelve": 12, "thirteen": 13,
        "fourteen": 14, "fifteen": 15, "sixteen": 16,
        "seventeen": 17, "eighteen": 18, "nineteen": 19,
        "twenty": 20, "thirty": 30, "forty": 40,
        "fifty": 50, "sixty": 60, "seventy": 70,
        "eighty": 80, "ninety": 90
    }

    scales = {
        "hundred": 100, "thousand": 1000, "million": 1000000,
        "billion": 1000000000, "trillion": 1000000000000
    }

    total = 0
    final = 0

    text = text.replace("-", " ").replace(",", "").lower()
    words = text.split()

    if not words:
        raise ValueError("Input cannot be empty.")

    for word in words:
        if word in ("and", "a"):
            continue
        elif word in units:
            final += units[word]
        elif word == "hundred":
            final = (final or 1) * 100
        elif word in scales:
            total += (final or 1) * scales[word]
            final = 0
        else:
            raise ValueError(f"Unknown number word: '{word}'")

    return total + final


if __name__ == "__main__":
    num = input("Enter your number in words: ")

    try:
        result = word_to_num(num)
        print(f"Number: {result:,}")
    except ValueError as e:
        print("Error:", e)
