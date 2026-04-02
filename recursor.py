# recursor.py

import re
from difflib import get_close_matches


class DrugExtractor:
    def __init__(self):
        """
        Initialize drug database, patterns, and interactions
        """

        # Known drugs (expand later)
        self.known_drugs = [
            "metformin",
            "paracetamol",
            "ibuprofen",
            "amoxicillin",
            "atorvastatin",
            "aspirin",
            "pantoprazole",
            "azithromycin",
            "cetirizine"
        ]

        # Drug interaction rules
        self.interactions = {
            ("aspirin", "ibuprofen"): "Increased risk of stomach bleeding",
            ("metformin", "alcohol"): "Risk of lactic acidosis"
        }

        # Regex patterns
        self.patterns = [
            r"(?:tab|tablet|cap|capsule)?\s*([a-z]+)\s*\d+mg",
            r"(?:tab|tablet|cap|capsule)?\s*([a-z]+)"
        ]

    # 🔍 Step 1: Regex-based Extraction
    def regex_extract(self, text):
        found = []

        for pattern in self.patterns:
            matches = re.findall(pattern, text)
            found.extend(matches)

        return found

    # 🧹 Step 2: Remove Noise Words
    def remove_noise(self, words):
        noise_words = [
            "tab", "tablet", "cap", "capsule",
            "mg", "ml", "once", "twice", "daily",
            "after", "before", "meals", "needed"
        ]

        return [w for w in words if w not in noise_words]

    # 🧠 Step 3: Fuzzy Matching
    def fuzzy_match(self, words):
        matched = []

        for word in words:
            match = get_close_matches(word, self.known_drugs, n=1, cutoff=0.7)
            if match:
                matched.append(match[0])

        return matched

    # ⚡ Step 4: Direct Matching (NEW IMPROVEMENT)
    def direct_match(self, text):
        matched = []

        for drug in self.known_drugs:
            if drug in text:
                matched.append(drug)

        return matched

    # 🧠 Step 5: Normalize
    def normalize(self, drugs):
        return list(set(drugs))

    # 🚀 Step 6: Full Extraction Pipeline
    def extract(self, text):
        # Step 1: Regex extraction
        regex_words = self.regex_extract(text)

        # Step 2: Remove noise
        cleaned_words = self.remove_noise(regex_words)

        # Step 3: Fuzzy match
        fuzzy_drugs = self.fuzzy_match(cleaned_words)

        # Step 4: Direct match (important)
        direct_drugs = self.direct_match(text)

        # Step 5: Combine results
        all_drugs = fuzzy_drugs + direct_drugs

        # Step 6: Normalize
        final_drugs = self.normalize(all_drugs)

        return final_drugs

    # ⚠️ Step 7: Drug Interaction Checker
    def check_interactions(self, drugs):
        warnings = []

        for i in range(len(drugs)):
            for j in range(i + 1, len(drugs)):
                pair = (drugs[i], drugs[j])
                reverse_pair = (drugs[j], drugs[i])

                if pair in self.interactions:
                    warnings.append(self.interactions[pair])
                elif reverse_pair in self.interactions:
                    warnings.append(self.interactions[reverse_pair])

        return list(set(warnings))  # remove duplicates