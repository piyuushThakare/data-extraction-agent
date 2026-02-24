# agents/extraction_agent.py

from pydoc import text
import re


class ExtractionAgent:
    """
    Extracts structured user information from OCR text.
    """

    def extract_details(self, text: str) -> dict:
        return {
            "name": self.extract_name(text),
            "phone": self.extract_phone(text),
            "email": self.extract_email(text),
            "dob": self.extract_dob(text),
            "address": self.extract_address(text)
        }

    def extract_name(self, text: str) -> str:
        lines = text.split("\n")
        for line in lines:
            if line.strip().isupper() and len(line.split()) <= 3:
                return line.strip()
        return "Not Found"

    def extract_phone(self, text: str) -> str:
        match = re.search(r'\+?\d[\d\s]{8,15}', text)
        return match.group().strip() if match else "Not Found"

    def extract_email(self, text: str) -> str:
        matches = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)

        if matches:
           email = matches[0]

        # If email starts with extra capital O due to OCR noise
        if email.startswith("O") and "@" in email:
            possible_email = email[1:]
            if re.match(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', possible_email):
                return possible_email

        return email
        return "Not Found"



    def extract_dob(self, text: str) -> str:
        match = re.search(r'\b\d{2}[/-]\d{2}[/-]\d{4}\b', text)
        return match.group() if match else "Not Found"

    def extract_address(self, text: str) -> str:
        lines = text.split("\n")

        address_keywords = ["street", "road", "lane", "sector", "area", "near", "colony"]
        invalid_keywords = ["university", "college", "education", "certification"]

        for line in lines:
            line_lower = line.lower()

            if any(word in line_lower for word in invalid_keywords):
               continue

            if any(word in line_lower for word in address_keywords):
               return line.strip()

        # Check for 6 digit Indian PIN code
            if re.search(r"\b\d{6}\b", line):
               return line.strip()
        return "Not Found"
