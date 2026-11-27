# ==========================================
# EXERCISE 2: RECURSIVE FAULT TRACE
# ==========================================

LAST_NAME = "TALACAY"
SEED_NUM = 1
FAVORITE_ARTIST = "HOZIER"

fault_code = (
    len(LAST_NAME)
    + len(FAVORITE_ARTIST)
    + SEED_NUM
)

recursive_calls = 0


def trace_fault(code):

    global recursive_calls

    recursive_calls += 1

    print(
        f"Tracing Fault Code: {code}"
    )

    if code <= 1:
        return

    trace_fault(code - 1)


trace_fault(fault_code)

print("\nAssessment Data")
print("-" * 30)

print("Generated Fault Code:")
print(fault_code)

print("\nNumber of Recursive Calls:")
print(recursive_calls)

print("\nFinal Output:")
print("Fault Trace Completed")