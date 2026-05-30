# Email Address Extractor

This beginner-friendly Python automation project reads text from `input.txt`, extracts email addresses using the `re` module, removes duplicates, and saves the final list into `emails.txt`.

## Files

- `extract_emails.py` - main Python script
- `input.txt` - text file that contains sample data
- `emails.txt` - output file created after running the script

## How the Project Works

1. The script opens and reads `input.txt`.
2. It uses a Regular Expression to find email addresses in the text.
3. It stores the found emails in a list.
4. It removes duplicate emails using a set.
5. It optionally sorts the emails alphabetically.
6. It saves the final emails into `emails.txt`.
7. It prints the total emails found, the extracted email list, and a success message.

The script also handles common errors, such as a missing `input.txt`, an empty file, or no email addresses being found.

## Example `input.txt`

```text
Contact List

For general help, email support@example.com.
For sales questions, contact sales.team@company.org.
For job openings, write to hr.recruitment@business.co.in.

Duplicate email for testing: support@example.com
Another team member: john.doe123@gmail.com
Project updates: updates-2026@newsletter.net

Invalid examples that should not be extracted:
admin@
wrong.email.com
test@domain
```

## Example Terminal Output

```text
Email Extractor Result
----------------------
Total emails found: 6
Unique emails saved: 5

List of extracted emails:
- hr.recruitment@business.co.in
- john.doe123@gmail.com
- sales.team@company.org
- support@example.com
- updates-2026@newsletter.net

Success: Emails have been saved to emails.txt.
```

## How to Run

1. Open a terminal.
2. Go to the project folder:

```bash
cd "c:\Users\Anubhav Prakash\Music\Code Alpha\T3\Email_Automation_Task"
```

3. Make sure `input.txt` exists in this folder.
4. Run the Python script:

```bash
python extract_emails.py
```

5. Open `emails.txt` to see the saved email addresses.

## Alphabetical Order Option

The script saves emails alphabetically by default.

To turn this off, open `extract_emails.py` and change:

```python
SAVE_ALPHABETICALLY = True
```

to:

```python
SAVE_ALPHABETICALLY = False
```

## Future Improvements

- Add a menu so the user can choose whether to sort emails.
- Let the user enter custom input and output file names.
- Save email addresses to a CSV file.
- Count how many duplicate emails were removed.
- Improve the Regular Expression for stricter email validation.
