import re


# File names used by this project.
INPUT_FILE = "input.txt"
OUTPUT_FILE = "emails.txt"

# Bonus option:
# Keep this as True to save emails in alphabetical order.
# Change it to False if you want to keep the first-found order.
SAVE_ALPHABETICALLY = True


def read_input_file(file_name):
    """Read and return all text from the input file."""
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print("Error: input.txt file was not found.")
        print("Please create input.txt in this folder and try again.")
        return None


def find_emails(text):
    """Find email addresses in the given text using regular expressions."""
    email_pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    return re.findall(email_pattern, text)


def remove_duplicates(email_list):
    """Remove duplicate emails while keeping the original order."""
    unique_emails = []
    seen_emails = set()

    for email in email_list:
        if email not in seen_emails:
            unique_emails.append(email)
            seen_emails.add(email)
        else:
            # This else block is here to clearly show duplicates are skipped.
            pass

    return unique_emails


def save_emails(file_name, email_list):
    """Save each email address on a new line in the output file."""
    with open(file_name, "w", encoding="utf-8") as file:
        for email in email_list:
            file.write(email + "\n")


def display_results(total_found, unique_emails):
    """Display clean output in the terminal."""
    print("\nEmail Extractor Result")
    print("----------------------")
    print(f"Total emails found: {total_found}")
    print(f"Unique emails saved: {len(unique_emails)}")

    print("\nList of extracted emails:")
    for email in unique_emails:
        print(f"- {email}")


def main():
    """Run the email extraction program."""
    content = read_input_file(INPUT_FILE)

    if content is None:
        return

    if content.strip() == "":
        print("Error: input.txt is empty.")
        print("Please add some text with email addresses and try again.")
        return

    found_emails = find_emails(content)

    if len(found_emails) == 0:
        print("No email addresses were found in input.txt.")
        return

    unique_emails = remove_duplicates(found_emails)

    if SAVE_ALPHABETICALLY:
        unique_emails.sort()

    display_results(len(found_emails), unique_emails)
    save_emails(OUTPUT_FILE, unique_emails)

    print(f"\nSuccess: Emails have been saved to {OUTPUT_FILE}.")


if __name__ == "__main__":
    main()
