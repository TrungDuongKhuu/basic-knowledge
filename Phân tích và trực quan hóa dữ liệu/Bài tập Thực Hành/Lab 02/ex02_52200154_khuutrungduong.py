"""# 3.Exercise

## Exercise 1
"""
import re

print("Exercise 1: ")

# 1. . (Dot): Matches any character (except newline).
text = "Hello, world!"
pattern = r"H.llo"  # Matches "Hello"
match = re.search(pattern, text)
print(f"Dot example: {match.group(0)}")

# 2. ^ (Caret): Matches the beginning of the string.
text = "Hello, world!"
pattern = r"^Hello" # Matches "Hello" at the beginning of string
match = re.search(pattern, text)
print(f"Caret example: {match.group(0)}")


# 3. $ (Dollar): Matches the end of the string.
text = "Hello, world!"
pattern = r"world!$"# Matches "world!" at the end of string
match = re.search(pattern, text)
if match:
  print(f"Dollar example: {match.group(0)}")
else:
  print("Dollar Example: No match found")


# 4. * (Asterisk): Matches zero or more occurrences of the preceding character.
text = "colouuur"
pattern = r"colou*r"  # Matches "color", "colour", "colouur", etc.
match = re.search(pattern, text)
print(f"Asterisk example: {match.group(0)}")


# 5. + (Plus): Matches one or more occurrences of the preceding character.
text = "colouuur"
pattern = r"colou+r"  # Matches "colour", "colouur", etc. (but not "color")
match = re.search(pattern, text)
print(f"Plus example: {match.group(0)}")


# 6. ? (Question Mark): Matches zero or one occurrence of the preceding character.
text = "color"
pattern = r"colou?r"  # Matches "color" or "colour"
match = re.search(pattern, text)
print(f"Question mark example: {match.group(0)}")

# 7. {m} (Curly Braces): Matches exactly m occurrences of the preceding character.
text = "123456"
pattern = r"\d{3}" # Matches exactly 3 digits
match = re.search(pattern, text)
print(f"Curly braces example: {match.group(0)}")

# 8. {m,n} (Curly Braces): Matches between m and n occurrences of the preceding character.
text = "1234567890"
pattern = r"\d{3,5}" # Matches 3, 4 or 5 digits
match = re.search(pattern, text)
print(f"Curly braces range example: {match.group(0)}")


# 9. \ (Backslash): Escapes special characters or signals a special sequence.
text = "100\\%"
pattern = r"\\%"
match = re.search(pattern, text)
print(f"Backslash example: {match.group(0)}")

# 10. [] (Square Brackets): Defines a character set.
text = "apple"
pattern = r"[aeiou]" # Matches any vowel
matches = re.findall(pattern, text)
print(f"Square brackets example: {matches}")

# 11. | (Pipe): Acts as an "or" operator.
text = "cat"
pattern = r"cat|dog"  # Matches "cat" or "dog"
match = re.search(pattern, text)
print(f"Pipe example: {match.group(0)}")

# 12. () (Parentheses): Creates a capturing group.
text = "My phone number is 123-456-7890."
pattern = r"(\d{3})-(\d{3})-(\d{4})"
match = re.search(pattern, text)

if match:
  print("Area code:", match.group(1))
  print("Prefix:", match.group(2))
  print("Line Number:", match.group(3))


"""## Exercise 2"""

def count_word_occurrences(input_filename, output_filename):
    try:
        with open(input_filename, 'r', encoding='utf-8') as infile:
            text = infile.read()
    except FileNotFoundError:
        print(f"Error: Input file '{input_filename}' not found.")
        return

    # Remove punctuation and convert to lowercase
    text = re.sub(r'[^\w\s]', '', text).lower()

    word_counts = {}
    for word in text.split():
      if word:  # check for empty strings
        word_counts[word] = word_counts.get(word, 0) + 1

    unique_words = len(word_counts)

    with open(output_filename, 'w', encoding='utf-8') as outfile:
        outfile.write(str(unique_words) + '\n')
        for word, count in word_counts.items():
            outfile.write(f"{word} {count}\n")

# Call the function to process the file
print()
print("Exercise 2: ")
count_word_occurrences("text.txt", "output.txt")

"""## Exercise 3"""

# List of courses
courses = [
    "100 MAT Mathematics",
    "101 PHY Physics",
    "102 CHE Chemistry",
    "103 BIO Biology",
    "104 ENG English",
    "105 CSC Computer Science",
    "106 HIS History",
    "107 ECON Economics",
    "108 PSY Psychology",
    "109 ART Art & Design"]

# Regular expression pattern to capture course number, course code, and course name
pattern = r"(\d{3})\s([A-Za-z]+)\s([A-Za-z\s&]+)"

# Function to extract course details
def extract_course_details(courses):
    course_details = []

    for course in courses:
        match = re.match(pattern, course)
        if match:
            # Extract the course number, code, and name from the match
            course_number = match.group(1)
            course_code = match.group(2)
            course_name = match.group(3)
            course_details.append((course_number, course_code, course_name.strip()))

    return course_details

# Extract course details
extracted_courses = extract_course_details(courses)

# Print the extracted courses
print()
print("Exercise 3: ")
for course in extracted_courses:
    print(f"Course Number: {course[0]}, Course Code: {course[1]}, Course Name: {course[2]}")