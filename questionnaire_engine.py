from questionnaire import QUESTION_BANK, CONDITIONAL_QUESTIONS


def show_instructions():
    """
    Display questionnaire instructions.
    """

    print("\n" + "=" * 50)
    print("STRIDE Threat Modeling Questionnaire")
    print("=" * 50)

    print("\nInstructions:")
    print("- Enter y for Yes")
    print("- Enter n for No")
    print("- For multiple-choice questions, enter the option number")

    input("\nPress Enter to begin...")


def ask_yes_no(question_text):
    """
    Ask a yes/no question and only accept y or n.
    """

    while True:
        answer = input(f"{question_text} (y/n): ").strip().lower()

        if answer == "y":
            return "yes"

        if answer == "n":
            return "no"

        print("Invalid input. Please enter y or n.")


def ask_choice(question):
    """
    Ask a multiple-choice question and return the selected option.
    """

    options = question["options"]

    print(f"\n{question['question']}")

    for index, option in enumerate(options, start=1):
        print(f"{index}. {option}")

    while True:
        choice = input("Select an option number: ").strip()

        if choice.isdigit():
            choice_number = int(choice)

            if 1 <= choice_number <= len(options):
                return options[choice_number - 1]

        print("Invalid choice. Please select a valid option number.")


def ask_question(question):
    """
    Ask one question based on its type.
    """

    if question["type"] == "yes_no":
        return ask_yes_no(question["question"])

    if question["type"] == "choice":
        return ask_choice(question)

    return None


def ask_conditional_questions(selected_option, answers):
    """
    Ask follow-up questions based on selected choice.
    """

    if selected_option == "both":
        conditional_keys = ["otp", "reset_link"]
    else:
        conditional_keys = [selected_option]

    for key in conditional_keys:

        if key not in CONDITIONAL_QUESTIONS:
            continue

        print(f"\n--- Follow-up questions for {key} ---")

        for question in CONDITIONAL_QUESTIONS[key]:
            answer = ask_question(question)
            answers[question["id"]] = answer


def ask_questions(components):
    """
    Ask questions based on detected components.
    """

    show_instructions()

    answers = {}
    for component in components:

        if component not in QUESTION_BANK:
            continue

        print(f"\n===== {component.upper()} QUESTIONS =====")

        questions = QUESTION_BANK[component]

        for question in questions:
            answer = ask_question(question)

            answers[question["id"]] = answer

            if question["id"] == "password_reset_method":
                ask_conditional_questions(answer, answers)

    return answers