# parser.py

import re


class PrescriptionParser:
    def __init__(self):
        """
        Initialize abbreviation mappings and patterns
        """

        # Common medical abbreviations
        self.abbreviations = {
            "od": "once daily",
            "bd": "twice daily",
            "tds": "three times daily",
            "qid": "four times daily",
            "hs": "at bedtime",
            "sos": "as needed",
            "prn": "as needed",
            "ac": "before meals",
            "pc": "after meals",
        }

    # 🧹 Step 1: Basic Cleaning
    def clean_text(self, text):
        text = text.lower()

        # Remove unwanted symbols but keep + and numbers
        text = re.sub(r"[^a-z0-9\s\+\.\-]", " ", text)

        # Normalize spaces
        text = re.sub(r"\s+", " ", text).strip()

        return text

    # 🔤 Step 2: Expand Abbreviations
    def expand_abbreviations(self, text):
        words = text.split()
        expanded_words = []

        for word in words:
            if word in self.abbreviations:
                expanded_words.append(self.abbreviations[word])
            else:
                expanded_words.append(word)

        return " ".join(expanded_words)

    # 💊 Step 3: Normalize Dosage Patterns
    def normalize_dosage(self, text):
        """
        Example:
        500 mg → 500mg
        """
        text = re.sub(r"(\d+)\s*mg", r"\1mg", text)
        text = re.sub(r"(\d+)\s*ml", r"\1ml", text)
        return text

    # 📋 Step 4: Split into Lines (for multi-line prescriptions)
    def split_lines(self, text):
        return [line.strip() for line in text.split("\n") if line.strip()]

    # 🧠 Step 5: Full Parse Pipeline
    def parse(self, raw_text):
        # Step 1: Clean
        cleaned = self.clean_text(raw_text)

        # Step 2: Normalize dosage
        normalized = self.normalize_dosage(cleaned)

        # Step 3: Expand abbreviations
        expanded = self.expand_abbreviations(normalized)

        # Step 4: Split lines (optional use)
        lines = self.split_lines(expanded)

        return {
            "raw": raw_text,
            "cleaned": expanded,
            "lines": lines
        }
    
    