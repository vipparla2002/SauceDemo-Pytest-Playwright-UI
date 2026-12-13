"""Test data for saucedemo.com. These are the public demo accounts shown on its login page."""

PASSWORD = "secret_sauce"

STANDARD_USER = "standard_user"
LOCKED_OUT_USER = "locked_out_user"
PROBLEM_USER = "problem_user"
PERFORMANCE_GLITCH_USER = "performance_glitch_user"
ERROR_USER = "error_user"
VISUAL_USER = "visual_user"

# Every account that is allowed to log in.
USERS_WHO_CAN_LOG_IN = [
    STANDARD_USER,
    PROBLEM_USER,
    PERFORMANCE_GLITCH_USER,
    ERROR_USER,
    VISUAL_USER,
]

CUSTOMER = {"first_name": "John", "last_name": "Doe", "postal_code": "500001"}

BACKPACK = "Sauce Labs Backpack"
