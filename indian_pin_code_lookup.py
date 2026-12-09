"""Indian PIN Code Lookup - validate a PIN code and find its postal circle/region.

Stdlib only. Uses the real first-digit postal zone system of India Post:
1 Delhi/Haryana/Punjab/HP/J&K, 2 UP/Uttarakhand, 3 Rajasthan/Gujarat,
4 Maharashtra/Goa/MP/Chhattisgarh, 5 AP/Telangana/Karnataka,
6 TN/Kerala/Puducherry, 7 WB/Odisha/North-East, 8 Bihar/Jharkhand,
9 Army Postal Service / Functional.
Run:  python3 indian_pin_code_lookup.py 110001
       python3 indian_pin_code_lookup.py 400001 560001 700001
"""
import argparse
import sys

ZONES = {
    "1": "Delhi, Haryana, Punjab, Himachal Pradesh, Jammu & Kashmir, Ladakh",
    "2": "Uttar Pradesh, Uttarakhand",
    "3": "Rajasthan, Gujarat, Daman & Diu, Dadra & Nagar Haveli",
    "4": "Maharashtra, Goa, Madhya Pradesh, Chhattisgarh",
    "5": "Andhra Pradesh, Telangana, Karnataka",
    "6": "Tamil Nadu, Kerala, Puducherry",
    "7": "West Bengal, Odisha, North-Eastern states",
    "8": "Bihar, Jharkhand",
    "9": "Army Postal Service (APO) / Functional PIN codes",
}

# Well-known PIN codes (post office, city)
KNOWN = {
    "110001": "Connaught Place, New Delhi",
    "400001": "Fort, Mumbai",
    "560001": "Bangalore GPO, Bengaluru",
    "700001": "Kolkata GPO, Kolkata",
    "600001": "Chennai GPO, Chennai",
    "500001": "Hyderabad GPO, Hyderabad",
    "302001": "Jaipur GPO, Jaipur",
    "380001": "Ahmedabad GPO, Ahmedabad",
    "411001": "Pune GPO, Pune",
    "800001": "Patna GPO, Patna",
}


def lookup(pin):
    if not (len(pin) == 6 and pin.isdigit()):
        return f"{pin}: INVALID - PIN codes are exactly 6 digits."
    zone = ZONES[pin[0]]
    known = KNOWN.get(pin, "")
    line = f"{pin}: Valid PIN code. Postal circle/region: {zone}."
    if known:
        line += f" Known office: {known}."
    return line


def main(argv=None):
    p = argparse.ArgumentParser(description="Indian PIN Code Lookup")
    p.add_argument("pins", nargs="+", help="One or more 6-digit PIN codes")
    args = p.parse_args(argv)
    for pin in args.pins:
        print(lookup(pin))
    return 0


if __name__ == "__main__":
    sys.exit(main())
