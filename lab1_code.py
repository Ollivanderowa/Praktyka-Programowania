def add(numbers):
    if numbers=="":
        return 0
    if '\n' in numbers:
        numbers = numbers.replace('\n', ',')
    parts=numbers.split(",")
    parsed_numbers = list(map(int, numbers.split(',')))
    negative_numbers = [str(num) for num in parsed_numbers if num < 0]
    if negative_numbers:
        raise ValueError(f"negatives not allowed: {', '.join(negative_numbers)}")
    return sum(int(x) for x in parts)