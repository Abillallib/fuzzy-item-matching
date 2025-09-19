import pandas as pd
from rapidfuzz import process, fuzz
from tqdm import tqdm  

# --- Load workbook ---
file_path = r"C:\path\Matching.xlsx"

# Load both sheets
source1_df = pd.read_excel(file_path, sheet_name="Source_1")
source2_df = pd.read_excel(file_path, sheet_name="Source_2")

# --- Normalize column names ---
source1_df.columns = source1_df.columns.str.strip()
source2_df.columns = source2_df.columns.str.strip()

# Clean string fields
source1_df["combined_item_data_s1"] = source1_df["combined_item_data_s1"].astype(str).fillna("")
source2_df["combined_item_data_s2"] = source2_df["combined_item_data_s2"].astype(str).fillna("")

# ---------------------------
# STEP 1: Exact matches
# ---------------------------
exact_matches = source1_df.merge(
    source2_df,
    left_on="combined_item_data_s1",
    right_on="combined_item_data_s2",
    how="inner",
    suffixes=("_s1", "_s2")
)
exact_matches["Match %"] = 100  # full confidence if exact

# Track unmatched s1 items
matched_s1_idx = exact_matches["combined_item_data_s1"].tolist()
unmatched_s1 = source1_df[~source1_df["combined_item_data_s1"].isin(matched_s1_idx)].copy()

# Build list of s2 choices for fuzzy match
s2_choices = source2_df["combined_item_data_s2"].tolist()

# ---------------------------
# STEP 2: Fuzzy matches
# ---------------------------
fuzzy_results = []
for idx, row in tqdm(unmatched_sa.iterrows(), total=len(unmatched_s1), description="Fuzzy matching"):
    query = row["combined_item_data_s1"]

    if not query.strip():  # Skip blanks
        continue

    best = process.extractOne(query, s2_choices, scorer=fuzz.token_sort_ratio)

    if best:
        best_match, score, match_idx = best
        s2_row = source2_df.iloc[match_idx]

        combined_row = {
            "item_s1": row.get("item", ""),
            "description_s1": row.get("description", ""),
            "combined_item_data_s1": row["combined_item_data_s1"],
            "item_s2": s2_row.get("item", ""),
            "description_s2": s2_row.get("description", ""),
            "combined_item_data_s2": s2_row["combined_item_data_s2"],
            "tariff_code_s2": s2_row.get("Tariff Code", ""),  
            "Match %": score
        }
        fuzzy_results.append(combined_row)

fuzzy_matches = pd.DataFrame(fuzzy_results)

# ---------------------------
# STEP 3: Combine exact + fuzzy
# ---------------------------
final_df = pd.concat([exact_matches, fuzzy_matches], ignore_index=True)
final_df = final_df[[
    "item_s1", "description_s1", "combined_item_data_s1",
    "item_s2", "description_s2", "combined_item_data_s2", "tariff_code_s2",
    "Match %"
]]
# ----------------------------------
# STEP 4: Save results to new file
# ----------------------------------
with pd.ExcelWriter(file_path, mode="a", engine="openpyxl", if_sheet_exists="replace") as writer:
    final_df.to_excel(writer, sheet_name="Matched Results", index=False)

print("Matching complete. Results saved to 'Matched Results' sheet.")
