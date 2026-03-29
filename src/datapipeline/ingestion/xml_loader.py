import xml.etree.ElementTree as ET
from typing import List, Dict, Any


def load_xml(filepath: str) -> List[Dict[str, Any]]:
    """Loads an XML file and returns a list of dictionaries."""
    try:
        tree = ET.parse(filepath)
        root = tree.getroot()

        records = []
        # Loop through each row (usually <record>)
        for child in root:
            record_dict = {}
            # Loop through each column (e.g., <user_id>, <track_name>)
            for element in child:
                record_dict[element.tag] = element.text
            records.append(record_dict)

        return records
    except Exception as e:
        raise Exception(f"Failed to load XML {filepath}: {e}")
