import os
import PyPDF2

def protect_pdf(input_path, output_path, password): try:
if not os.path.exists(input_path):
print(f"[!] Error: The file '{input_path}' was not found.") return
with open(input_path, "rb") as pdf_file: reader = PyPDF2.PdfReader(pdf_file)

if len(reader.pages) == 0:
print("[!] Error: The input PDF has no pages or is not readable.") return

writer = PyPDF2.PdfWriter()

for page_num in range(len(reader.pages)): writer.add_page(reader.pages[page_num])

writer.encrypt(password)

with open(output_path, "wb") as output_file: writer.write(output_file)
print(f"[+] Success: Password-protected PDF saved as '{output_path}'") except PyPDF2.errors.PdfReadError:
print("[!] Error: The input file is not a valid PDF or is corrupted.")
except Exception as e:
print(f"[!] Unexpected error: {e}") def main_menu():
print("	PDF Protection Tool (Python)	") 
print("1. Protect a PDF with password") print("2. Exit")
choice = input("Enter your choice (1/2): ").strip() return choice

def run_tool(): while True:
choice = main_menu()

if choice == "1":
input_path = input("Enter the path of the input PDF file: ").strip()
output_path = input("Enter the name/path for the protected PDF: ").strip() password = input("Set a password for this PDF: ").strip()


if not password:
print("[!] Password cannot be empty. Please try again.") continue

protect_pdf(input_path, output_path, password)

again = input("Do you want to protect another PDF? (y/n): ").strip().lower() if again != "y":
print("Exiting the tool. Goodbye!") break

elif choice == "2":
print("Exiting the tool. Goodbye!") break
else:
print("[!] Invalid choice. Please enter 1 or 2.\n")

if  name  == " main ": run_tool()
 
