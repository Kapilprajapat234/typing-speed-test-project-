
def calculate_wpm(typed_text, time_taken):
    words = len(typed_text.split())   
    time_minutes = time_taken / 60    

    if time_minutes == 0:
        return 0

    wpm = words / time_minutes
    return round(wpm, 2)


def calculate_accuracy(original_text, typed_text):
    correct_chars = 0


    for i in range(min(len(original_text), len(typed_text))):
        if original_text[i] == typed_text[i]:
            correct_chars += 1

    total_chars = len(original_text)

    if total_chars == 0:
        return 0

    accuracy = (correct_chars / total_chars) * 100
    return round(accuracy, 2)