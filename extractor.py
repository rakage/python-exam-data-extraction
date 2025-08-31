import re
import json
import pandas as pd
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

def parse_address(text):
    location_pattern = r"Location: (.*?)(?=\n|$)"
    location_match = re.search(location_pattern, text)
    
    if not location_match:
        return None
    
    address = location_match.group(1).strip()
    
    address_pattern = r"""
        (\d+)\s+                    # street number
        ([^,]+?)\s*,\s*            # street name
        ([^,]+?)\s*,\s*            # city
        ([A-Z]{2})\s+              # state
        (\d{5})\s*,\s*             # zip code
        (.+)$                       # country
    """
    
    match = re.search(address_pattern, address, re.VERBOSE)
    
    if match:
        return {
            'street_number': match.group(1),
            'street_name': match.group(2).strip(),
            'city': match.group(3).strip(),
            'state': match.group(4),
            'zip_code': match.group(5),
            'country': match.group(6).strip()
        }
    return None

def validate_property_details(details):
    """
    Validate extracted property details.
    Returns a tuple (is_valid, error_messages).
    """
    errors = []
    
    # Validate property_id: should be alphanumeric with dashes
    if not details['property_id'] or not re.match(r"^[\w-]+$", details['property_id']):
        errors.append(f"Invalid property ID: {details['property_id']}")
    
    # Validate contact_email: should be a valid email
    if details['contact_email'] and not re.match(r"[^@]+@[^@]+\.[^@]+", details['contact_email']):
        errors.append(f"Invalid email: {details['contact_email']}")
    
    # Validate year_built: should be a valid 4-digit year
    if details['year_built'] and not re.match(r"^\d{4}$", details['year_built']):
        errors.append(f"Invalid year built: {details['year_built']}")
    
    # Validate square_footage: should be a positive number
    if details['square_footage'] and not details['square_footage'].isdigit():
        errors.append(f"Invalid square footage: {details['square_footage']}")
    
    # Validate lot_size: should be a positive number
    if details['lot_size'] and not re.match(r"^\d+(\.\d+)?$", details['lot_size']):
        errors.append(f"Invalid lot size: {details['lot_size']}")
    
    return (len(errors) == 0, errors)

def parse_property_details(text):
    # Extract property ID
    property_id_match = re.search(r'ID: ([\w-]+)', text)
    property_id = property_id_match.group(1) if property_id_match else None
    
    # Extract contact details
    contact_pattern = r'Contact: ([^|]+)\(([^)]+)\)\s*\|\s*([^\n]+)'
    contact_match = re.search(contact_pattern, text)
    if contact_match:
        contact_name = contact_match.group(1).strip()
        contact_type = contact_match.group(2).strip()
        contact_email = contact_match.group(3).strip()
    else:
        contact_name = contact_type = contact_email = None
    
    # Extract additional details
    year_built_match = re.search(r'Built (\d{4})', text)
    year_built = year_built_match.group(1) if year_built_match else None
    
    sq_ft_match = re.search(r'Sq Ft: ([\d,]+)', text)
    square_footage = sq_ft_match.group(1).replace(',', '') if sq_ft_match else None
    
    lot_size_match = re.search(r'Lot: ([\d.]+)\s*acres', text)
    lot_size = lot_size_match.group(1) if lot_size_match else None
    
    # Get address details
    address_details = parse_address(text)
    
    # Combine all details
    property_details = {
        'property_id': property_id,
        'contact_name': contact_name,
        'contact_email': contact_email,
        'contact_type': contact_type,
        'year_built': year_built,
        'square_footage': square_footage,
        'lot_size': lot_size,
        'date_extracted': datetime.now().strftime('%Y-%m-%d'),
        **address_details
    }
    
    # Validate extracted details
    is_valid, errors = validate_property_details(property_details)
    if not is_valid:
        print(f"Errors in property {property_id}: {', '.join(errors)}")
        return None  # or return some indicator for invalid entries
    
    return property_details

def save_to_multiple_formats(data, base_filename):
    # Save as JSON
    with open(f'{base_filename}.json', 'w') as f:
        json.dump(data, f, indent=4)
    
    # Convert to DataFrame and save as CSV and XLSX
    df = pd.DataFrame([data])
    df.to_csv(f'{base_filename}.csv', index=False)
    df.to_excel(f'{base_filename}.xlsx', index=False)

def process_property_details(texts):
    # Use ThreadPoolExecutor to process multiple property details in parallel
    with ThreadPoolExecutor() as executor:
        results = list(executor.map(parse_property_details, texts))
    
    # Save valid results to multiple formats
    for result in results:
        if result:
            save_to_multiple_formats(result, f'property_details_{result["property_id"]}')
    
    return results

# Example texts containing property details
texts = [
    """PROPERTY DETAILS - ID: PRO-2024-0123
    Location: 742 Evergreen Terrace, Springfield, ST 12345, United States
    Contact: Jane Doe (Primary) | john.doe@email.com
    Additional Details: Built 1983 | Sq Ft: 2,400 | Lot: 0.25 acres
    Last Updated: March 15, 2024 by Agent#A552""",
    
    """PROPERTY DETAILS - ID: PRO-2024-0124
    Location: 123 Oak Street, Anytown, AT 67890, Canada
    Contact: John Smith (Secondary) | john.smith@email.com
    Additional Details: Built 1990 | Sq Ft: 1,800 | Lot: 0.35 acres
    Last Updated: March 16, 2024 by Agent#B782""",
]

# Process and save property details
property_details = process_property_details(texts)

# Print extracted details for verification
for property_detail in property_details:
    if property_detail:
        print("Extracted Property Details:")
        for key, value in property_detail.items():
            print(f"{key}: {value}")
