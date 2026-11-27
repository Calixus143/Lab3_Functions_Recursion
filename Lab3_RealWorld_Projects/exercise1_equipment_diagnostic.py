# ==========================================
# EXERCISE 1: EQUIPMENT DIAGNOSTIC SYSTEM
# ==========================================

LAST_NAME = "TALACAY"
SEED_NUM = 1
FAVORITE_ARTIST = "HOZIER"


# ------------------------------------------
# Decorator
# ------------------------------------------

def diagnostic_logger(func):

    def wrapper(*args, **kwargs):

        print("\n=== EXECUTION LOG START ===")

        result = func(*args, **kwargs)

        print("=== EXECUTION LOG END ===\n")

        return result

    return wrapper


# ------------------------------------------
# Generate Student-Specific Data
# ------------------------------------------

def generate_equipment_readings():

    return [
        len(LAST_NAME) * 10,
        len(FAVORITE_ARTIST) * 12,
        (SEED_NUM + len(LAST_NAME)) * 5,
        (SEED_NUM * 20) + len(FAVORITE_ARTIST)
    ]


# ------------------------------------------
# Validation Function
# ------------------------------------------

def validate_readings(readings):

    for reading in readings:

        if reading < 0:
            raise ValueError(
                "Invalid reading detected."
            )

    return True


# ------------------------------------------
# Calculation Function
# ------------------------------------------

def calculate_average(readings):
    return sum(readings) / len(readings)


# ------------------------------------------
# Classification Function
# ------------------------------------------

def classify_equipment(average):

    if average >= 70:
        return "EXCELLENT"

    elif average >= 50:
        return "GOOD"

    elif average >= 30:
        return "WARNING"

    else:
        return "CRITICAL"


# ------------------------------------------
# Main Diagnostic Process
# ------------------------------------------

@diagnostic_logger
def run_diagnostic():

    equipment_data = (
        generate_equipment_readings()
    )

    validate_readings(
        equipment_data
    )

    average_reading = (
        calculate_average(
            equipment_data
        )
    )

    equipment_status = (
        classify_equipment(
            average_reading
        )
    )

    print("Assessment Data")
    print("-" * 30)

    print(
        "Generated Equipment Data:",
        equipment_data
    )

    print(
        "Validation Result: VALID"
    )

    print(
        "Diagnostic Result:",
        equipment_status
    )

    print(
        "Average Reading:",
        round(
            average_reading,
            2
        )
    )

    print("\nFinal Output")
    print("-" * 30)

    print(
        f"Equipment Status = "
        f"{equipment_status}"
    )

    print(
        f"Average Reading = "
        f"{round(average_reading,2)}"
    )


try:
    run_diagnostic()

except ValueError as error:

    print(
        "Validation Error:",
        error
    )