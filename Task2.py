#Task Automation — Task 3
import re
import os

def extract_emails(input_file):
    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read()

    #Regex pattern to match email addresses
    pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    emails = re.findall(pattern, content)

    #Remove duplicates while preserving order
    seen = set()
    unique_emails = []
    for email in emails:
        if email.lower() not in seen:
            seen.add(email.lower())
            unique_emails.append(email)

    return unique_emails

def count_by_domain(emails):
    domain_count = {}
    for email in emails:
        domain = email.split("@")[1].lower()
        domain_count[domain] = domain_count.get(domain, 0) + 1

    print("\nEmails by Domain:")
    print(f"  {'-'*30}")
    for domain, count in sorted(domain_count.items(), key=lambda x: x[1], reverse=True):
        print(f"  {domain:<25} {count} email(s)")
    print(f"  {'-'*30}")

def search_by_domain(emails):
    query = input("\nSearch by domain (or press Enter to skip): ").strip().lower()
    if not query:
        return

    matches = [e for e in emails if query in e.split("@")[1].lower()]

    if not matches:
        print(f"No emails found for '{query}'.")
    else:
        print(f"\n{len(matches)} match(es) for '{query}':")
        for i, email in enumerate(matches, 1):
            print(f"    {i}. {email}")

def save_emails(emails, output_file):
    with open(output_file, "w", encoding="utf-8") as f:
        for email in emails:
            f.write(email + "\n")

def main():
    print("=" * 50)
    print("EMAIL EXTRACTOR")
    print("=" * 50)

    #Get input file
    input_file = input("\n  Enter the path to your .txt file: ").strip()

    if not os.path.exists(input_file):
        print(f"File '{input_file}' not found.")
        return

    if not input_file.endswith(".txt"):
        print("Warning: File does not have a .txt extension.")

    emails = extract_emails(input_file)

    if not emails:
        print("\nNo email addresses found in the file.")
        return

    print(f"\nFound {len(emails)} unique email(s):\n")
    for i, email in enumerate(emails, 1):
        print(f"    {i}. {email}")

    # Show domains
    count_by_domain(emails)

    # Search by domain
    search_by_domain(emails)

    # Save to output file
    output_file = input("\n  Enter output filename (e.g. emails.txt): ").strip()
    if not output_file:
        output_file = "extracted_emails.txt"

    save_emails(emails, output_file)
    print(f"\nEmails saved to '{output_file}'")
    print("\n  Thanks for using Email Extractor!\n")

if __name__ == "__main__":
    main()