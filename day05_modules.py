from utils import validator

print(validator.validate_response_time(10.0, 22.2))
print(validator.validate_response_time(25.0, 22.2))

print(validator.validate_status(200, 200))
print(validator.validate_status(200, 404))

print(validator.validate_text("test pass", "test pass"))
print(validator.validate_text("test pass", "test fail"))