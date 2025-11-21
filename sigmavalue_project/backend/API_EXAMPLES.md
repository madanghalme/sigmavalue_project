# API Example

POST /api/analyze/
- form-data:
  - file: (optional) csv or xlsx file
  - query: (optional) area name, or 'compare A and B'

Response JSON:
{
  "summary": "Filtered 3 rows for area matching 'Wakad'.",
  "chart": { "labels": ["2022","2023"], "datasets":[{"label":"Average Price","data":[12000,12500]}] },
  "table": [ { "year":2022, "area":"Wakad", ... }, ... ]
}
