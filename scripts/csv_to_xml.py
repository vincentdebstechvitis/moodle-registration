#!/usr/bin/env python3
import csv, sys, xml.etree.ElementTree as ET
from xml.dom import minidom

def csv_to_xml(csv_path, xml_path):
    root = ET.Element("users")
    root.set("xmlns:xsi", "http://www.w3.org/2001/XMLSchema-instance")
    root.set("xsi:noNamespaceSchemaLocation", "schema/users.xsd")
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            user = ET.SubElement(root, "user")
            # Only extract the fields we need
            for field in ["id","firstname","lastname","email","password","username"]:
                elem = ET.SubElement(user, field)
                elem.text = (row.get(field) or "").strip()
    raw = ET.tostring(root, encoding='unicode')
    parsed = minidom.parseString(raw)
    pretty = parsed.toprettyxml(indent="  ")
    lines = [l for l in pretty.splitlines() if l.strip()]
    with open(xml_path, 'w', encoding='utf-8') as f:
        f.write("\n".join(lines))
    print(f"[csv_to_xml] Written {xml_path}")

if __name__ == "__main__":
    csv_to_xml(sys.argv[1], sys.argv[2])
