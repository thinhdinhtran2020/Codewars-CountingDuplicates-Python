def duplicate_count(text):
    bank = {}
    count = 0
    for char in text:
        charLower = char.lower()
        if charLower not in bank:
            bank[charLower] = 1
        else:
            bank[charLower] += 1
    for key in bank:
        if bank[key] > 1:
            count += 1
    return count
