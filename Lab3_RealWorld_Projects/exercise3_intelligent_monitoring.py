# ==========================================
# EXERCISE 3
# INTELLIGENT EQUIPMENT MONITORING PIPELINE
# ==========================================

LAST_NAME = "TALACAY"
SEED_NUM = 1
FAVORITE_ARTIST = "HOZIER"


def execution_logger(func):

    def wrapper(*args, **kwargs):

        print("\n=== EXECUTION START ===")

        result = func(*args, **kwargs)

        print("=== EXECUTION END ===\n")

        return result

    return wrapper


def generate_telemetry():

    data = [
        len(LAST_NAME) * 8,
        len(FAVORITE_ARTIST) * 10,
        SEED_NUM * 20,
        (len(LAST_NAME) + SEED_NUM) * 6
    ]

    return data


def validate_data(values):

    for value in values:

        if value < 0:
            raise ValueError(
                "Invalid telemetry value"
            )

    return True


def telemetry_generator(values):

    for value in values:
        yield value


def recursive_analysis(data, index=0):

    if index == len(data):
        return 0

    return (
        data[index]
        + recursive_analysis(
            data,
            index + 1
        )
    )


@execution_logger
def run_pipeline():

    telemetry = (
        generate_telemetry()
    )

    validate_data(
        telemetry
    )

    processed = list(

        map(
            lambda x: x * 1.1,
            telemetry
        )

    )

    generator_data = list(
        telemetry_generator(
            processed
        )
    )

    total = recursive_analysis(
        generator_data
    )

    average = (
        total /
        len(generator_data)
    )

    if average >= 70:
        status = "EXCELLENT"

    elif average >= 50:
        status = "GOOD"

    else:
        status = "WARNING"

    print("Assessment Data")
    print("-" * 30)

    print(
        "Student-Specific Inputs:"
    )

    print(
        LAST_NAME,
        SEED_NUM,
        FAVORITE_ARTIST
    )

    print(
        "\nGenerated Telemetry Data:"
    )

    print(telemetry)

    print(
        "\nValid/Invalid Results:"
    )

    print("VALID")

    print(
        "\nProcessed Results:"
    )

    print(generator_data)

    print(
        "\nRecursive Analysis:"
    )

    print(
        round(total, 2)
    )

    print(
        "\nFinal Diagnostic Summary:"
    )

    print(
        "Average:",
        round(average, 2)
    )

    print(
        "Status:",
        status
    )


try:

    run_pipeline()

except ValueError as error:

    print(
        "Error:",
        error
    )