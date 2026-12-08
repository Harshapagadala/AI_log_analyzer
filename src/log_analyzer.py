
# ==========================================================
# PROJECT: AI LOG ANALYZER
# FILE: log_analyzer.py
#
# PURPOSE:
# Read application log files and identify errors
# and warnings.
#
# PYTHON CONCEPTS:
# 1. Functions
# 2. File handling
# 3. Lists
# 4. For loops
# 5. Conditional statements
# 6. Return statements
# ==========================================================

# Import the AI analysis function from our separate module
from llm_analyzer import analyze_with_llm

def read_logs(file_path):
    """
    CONCEPT: FILE HANDLING

    open() accesses a file.
    "r" means read mode.
    with automatically closes the file
    after the block finishes.

    readlines() reads each line and stores
    the lines in a list.
    """

    with open(file_path, "r") as file:
        logs = file.readlines()

    return logs


def analyze_logs(logs):
    """
    CONCEPT: FUNCTIONS + LISTS + LOOPS

    Accepts a list of logs.

    Iterates through each log entry and
    separates errors and warnings.
    """

    errors = []
    warnings = []

    # FOR LOOP: Iterates through every log entry
    for log in logs:

        # CONDITIONAL: Checks whether ERROR exists
        if "ERROR" in log:
            errors.append(log.strip())

        # ELIF: Checks warnings if the first
        # condition is false
        elif "WARN" in log:
            warnings.append(log.strip())

    # RETURN: Sends both lists back to the caller
    return errors, warnings


def main():
    """
    MAIN FUNCTION:
    Coordinates the execution of our program.
    """

    logs = read_logs("data/sample_logs.txt")

    errors, warnings = analyze_logs(logs)
    
    # Send detected errors and warnings to Gemini for investigation
    ai_report = analyze_with_llm(errors, warnings)

    # Display the AI-generated investigation
    print("\n========== AI INVESTIGATION ==========\n")
    print(ai_report)
    

    print("Total logs:", len(logs))
    print("Total errors:", len(errors))
    print("Total warnings:", len(warnings))


# ENTRY POINT:
# This condition ensures main() runs when
# this file is executed directly.
if __name__ == "__main__":
    main()
