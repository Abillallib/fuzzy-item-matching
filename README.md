# Fuzzy Item Matching
This repository contains a Python workflow to match items between two different systems or sources where the same items may be described differently with some amount of similarity. The workflow uses fuzzy string matching to identify likely matches and generates a similarity score for each match.

This system is valuable wherever data comes from multiple sources with inconsistent naming, particularly for inventory, procurement, compliance, pricing, and analytics. It automates matching, reduces errors, and saves operational time.

Key Features:

Input Data:
- Combines item numbers and descriptions from each source into a matching key for comparison.

Fuzzy Matching:
- Compares items across the two sources and calculates a match percentage.

Handles variations in spelling, formatting, or description text.

Output:
Generates a table containing:
-Source 1: item_S1, description_S1, combined_item_data_S1
-Source 2: item_S2, description_S2, combined_item_data_S2, Tariff Code_S2
-Match % – similarity score between items

Helps reconcile data, automate tariff code assignment, and reduce manual effort.
