#!/usr/bin/env python3
import re, sys, xml.etree.ElementTree as ET
from xml.dom import minidom

EMAIL_RE  = re.compile(r'^[A-Za-z0-9._\-]+@[A-Za-z0-9\-]+(\.[A-Za-z0-9\-]+)+$')
ID_RE     = re.compile(r'^\d{1,5}$')
HAS_UPPER = re.compile(r'[A-Z]')
HAS_DIGIT = re.compile(r'[0-9]')

def validate_user(user):
    errors = []
    fields = {child.tag: (child.text or "").strip() for child in user}
    for f in ["id","firstname","lastname","email","password","username"]:
        if not fields.get(f):
            errors.append(f"'{f}' is empty/missing")
    uid = fields.get("id","")
    if uid and not ID_RE.match(uid):
        errors.append(f"id '{uid}' must be 1-5 digits")
    email = fields.get("email","")
    if email:
        if len(email) > 30: errors.append(f"email too long ({len(email)} > 30)")
        if not EMAIL_RE.match(email): errors.append(f"email '{email}' invalid")
    pwd = fields.get("password","")
    if pwd:
        if len(pwd) < 8: errors.append(f"password too short ({len(pwd)} < 8)")
        if not HAS_UPPER.search(pwd): errors.append("password needs 1 uppercase")
        if not HAS_DIGIT.search(pwd): errors.append("password needs 1 digit")
    return errors

def clean_xml(input_path, output_path):
    tree = ET.parse(input_path)
    root = tree.getroot()
    kept, removed = 0, []
    for user in list(root.findall("user")):
        errors = validate_user(user)
        uid  = (user.find("id").text or "?") if user.find("id") is not None else "?"
        name = " ".join(filter(None,[
            (user.find("firstname").text or "") if user.find("firstname") is not None else "",
            (user.find("lastname").text  or "") if user.find("lastname")  is not None else ""]))
        if errors:
            root.remove(user)
            removed.append({"id":uid,"name":name,"errors":errors})
        else:
            kept += 1
    raw = ET.tostring(root, encoding='unicode')
    parsed = minidom.parseString(raw)
    pretty = parsed.toprettyxml(indent="  ")
    lines = [l for l in pretty.splitlines() if l.strip()]
    with open(output_path,'w',encoding='utf-8') as f:
        f.write("\n".join(lines))
    print(f"\n{'='*50}")
    print(f"  Users kept   : {kept}")
    print(f"  Users removed: {len(removed)}")
    for r in removed:
        print(f"  - ID={r['id']} {r['name']}")
        for e in r['errors']: print(f"      {e}")
    print(f"{'='*50}\n")
    print(f"[clean_users] Written {output_path}")

if __name__ == "__main__":
    clean_xml(sys.argv[1], sys.argv[2])
