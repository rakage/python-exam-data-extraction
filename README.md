# Property Details Extractor

## Overview

This Python script provides a robust solution for extracting and processing property details from structured text documents. It uses advanced regular expression parsing, validation, and multi-format export capabilities to handle property information extraction.

## Features

- Comprehensive Property Detail Extraction

  - Extract property ID
  - Parse full address details
  - Capture contact information
  - Collect property specifications

- Advanced Parsing

  - Regex-based extraction of property details
  - Flexible address parsing
  - Detailed validation of extracted information

- Multi-Format Export

  - Saves extracted data in:
    - JSON
    - CSV
    - Excel (XLSX)

- Parallel Processing
  - Uses ThreadPoolExecutor for efficient multi-property parsing

## Requirements

- Python 3.7+
- Required Libraries:
  - `re` (built-in)
  - `json` (built-in)
  - `pandas`
  - `datetime`
  - `concurrent.futures`

## Installation

1. Clone the repository
2. Install required dependencies:
   ```bash
   pip install pandas
   ```

## Usage

```python
from extractor import process_property_details

# Prepare your property detail texts
texts = [
    """PROPERTY DETAILS - ID: PRO-2024-0123
    Location: 742 Evergreen Terrace, Springfield, ST 12345, United States
    Contact: Jane Doe (Primary) | john.doe@email.com
    Additional Details: Built 1983 | Sq Ft: 2,400 | Lot: 0.25 acres
    Last Updated: March 15, 2024 by Agent#A552""",

    # Add more property texts...
]

# Process and extract details
property_details = process_property_details(texts)
```

## Extracted Information

The script captures the following property details:

- Property ID
- Street Number
- Street Name
- City
- State
- Zip Code
- Country
- Contact Name
- Contact Email
- Contact Type
- Year Built
- Square Footage
- Lot Size
- Extraction Date

## Validation

The script includes comprehensive validation for:

- Property ID format
- Email address validity
- Year built
- Square footage
- Lot size

## Output

For each valid property, the script generates:

- `property_details_{ID}.json`
- `property_details_{ID}.csv`
- `property_details_{ID}.xlsx`

## Error Handling

- Invalid property entries are printed with specific error messages
- Entries failing validation are skipped during processing

## Performance

- Utilizes multi-threading for parallel processing of property texts
- Efficient regex-based parsing minimizes computational overhead

## Customization

You can easily modify:

- Regular expression patterns
- Validation rules
- Export formats
