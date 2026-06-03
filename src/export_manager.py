import json
import csv
import io

def export_to_json(messages):
    """
    Converts the current chat history into a formatted JSON string.
    """
    return json.dumps(messages, indent=4, ensure_ascii=False)

def export_to_csv(messages):
    """
    Converts the current chat history into a CSV string.
    """
    if not messages:
        return ""
        
    # Use an in-memory string buffer
    output = io.StringIO()
    
    # Establish a clean, predictable column order
    ordered_fields = ["role", "content", "confidence", "feedback_given"]
    
    # Gather any extra dynamic keys just in case
    all_keys = set()
    for msg in messages:
        all_keys.update(msg.keys())
        
    final_fields = [f for f in ordered_fields if f in all_keys]
    final_fields += [f for f in all_keys if f not in ordered_fields]
    
    # Write to CSV
    writer = csv.DictWriter(output, fieldnames=final_fields)
    writer.writeheader()
    for msg in messages:
        writer.writerow(msg)
        
    return output.getvalue()
