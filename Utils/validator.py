def validate_status(actual, expected):
    return actual == expected


def validate_response_time(actual_time, max_time):
    return actual_time <= max_time


def validate_text(actual_text, expected_text):
    return actual_text == expected_text


if __name__ == "__main__":
    print("Executing Validator")