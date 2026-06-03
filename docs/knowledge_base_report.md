# Knowledge Base Generation Report

## Summary Statistics
- **Total Records Loaded:** 1479
- **Duplicates Removed:** 303
- **Final Record Count:** 1176

## Dataset Sources
- `data/dataset.json`: 300 records
- `data/dataset_enhanced.json`: 1175 records
- `data/interview_dataset.json`: 4 records

## Data Processing Steps
1. **Loaded** all available JSON datasets.
2. **Validated** JSON structure upon loading.
3. **Normalized** text by standardizing casing and removing special characters for comparison.
4. **Deduplicated** records based on the normalized question text.
5. **Generated** the final consolidated dataset at `data/knowledge_base.json`.