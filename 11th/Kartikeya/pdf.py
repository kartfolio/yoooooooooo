from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font("Arial", "B", 14)
        self.cell(0, 10, "Python String Functions Cheat Sheet", ln=True, align="C")
        self.ln(5)

    def chapter_title(self, title):
        self.set_font("Arial", "B", 12)
        self.cell(0, 10, title, ln=True)
        self.ln(2)

    def chapter_body(self, body):
        self.set_font("Arial", "", 10)
        self.multi_cell(0, 6, body)
        self.ln()

sections = {
    " Testing / Checking": [
        ("isalpha()", "Returns True if all characters are alphabetic"),
        ("isdigit()", "Returns True if all characters are digits"),
        ("isalnum()", "Returns True if all characters are alphanumeric"),
        ("islower()", "Returns True if all characters are lowercase"),
        ("isupper()", "Returns True if all characters are uppercase"),
        ("isspace()", "Returns True if all characters are whitespace"),
        ("istitle()", "Returns True if string is titlecased"),
        ("startswith(x)", "Returns True if string starts with substring x"),
        ("endswith(x)", "Returns True if string ends with substring x"),
        ("isascii()", "Returns True if all characters are ASCII"),
        ("isdecimal()", "Returns True if all characters are decimal characters"),
        ("isnumeric()", "Returns True if all characters are numeric"),
        ("isidentifier()", "Returns True if valid Python identifier"),
    ],
    "Changing Case": [
        ("lower()", "Converts all characters to lowercase"),
        ("upper()", "Converts all characters to uppercase"),
        ("capitalize()", "Capitalizes the first character"),
        ("title()", "Capitalizes the first letter of each word"),
        ("swapcase()", "Swaps uppercase ↔ lowercase"),
        ("casefold()", "Aggressive lowercasing for caseless matching"),
    ],
    "Trimming / Stripping": [
        ("strip()", "Removes leading and trailing whitespace"),
        ("lstrip()", "Removes leading whitespace"),
        ("rstrip()", "Removes trailing whitespace"),
        ("removeprefix(x)", "Removes prefix x if present (Python 3.9+)"),
        ("removesuffix(x)", "Removes suffix x if present (Python 3.9+)"),
    ],
    "Searching": [
        ("find(x)", "Returns lowest index of x, or -1"),
        ("rfind(x)", "Returns highest index of x, or -1"),
        ("index(x)", "Like find(), but raises error if not found"),
        ("rindex(x)", "Like rfind(), but raises error if not found"),
        ("count(x)", "Counts occurrences of substring x"),
    ],
    "Replacing / Modifying": [
        ("replace(old, new)", "Replaces all old substrings with new"),
        ("translate(table)", "Translates characters using a mapping"),
        ("zfill(width)", "Pads the string on the left with zeros"),
    ],
    "Splitting / Joining": [
        ("split()", "Splits string by whitespace (or delimiter)"),
        ("rsplit()", "Splits from the right"),
        ("splitlines()", "Splits on line boundaries (\\n, etc.)"),
        ("partition(x)", "Splits into 3 parts: before, separator, after"),
        ("rpartition(x)", "Like partition() but from right"),
        ("'sep'.join(list)", "Joins elements with the string as separator"),
    ],
    "Alignment / Formatting": [
        ("center(width)", "Centers the string in a field of given width"),
        ("ljust(width)", "Left-aligns string in given width"),
        ("rjust(width)", "Right-aligns string in given width"),
        ("format(...)", "Advanced string formatting"),
        ("format_map(mapping)", "Formatting with a dict"),
        ("maketrans()", "Creates translation table (used with translate)"),
    ],
    "Encoding / Decoding": [
        ("encode()", "Encodes string into bytes"),
        ("decode()", "Decodes bytes back into string"),
    ],
}

pdf = PDF()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)

for title, methods in sections.items():
    pdf.chapter_title(title)
    for method, desc in methods:
        pdf.chapter_body(f"{method}: {desc}")

pdf.output("Python_String_Functions_Cheat_Sheet.pdf")
print("PDF created successfully.")
