import re

# Accept URL from user
url = input("Enter a URL: ")

# Regular expression to validate URL
pattern = r"^(https?://)?(www\.)?[a-zA-Z0-9-]+\.[a-zA-Z]{2,}(/\S*)?$"

# Check URL validity
if re.match(pattern, url):
    print("Valid URL")
else:
    print("Invalid URL")