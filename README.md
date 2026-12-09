# Indian PIN Code Lookup

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Made in India](https://img.shields.io/badge/Made%20in-India-orange)

Validate an Indian PIN code and find its postal circle and region using India Post's zone system.

## Features

- Validates 6-digit PIN codes
- Maps the first digit to its real postal zone
- Recognises well-known GPO PIN codes
- Look up several PIN codes at once

## How to Run

```bash
python3 indian_pin_code_lookup.py
```

```bash
python3 indian_pin_code_lookup.py 110001 560001
```

No extra packages needed - Python standard library only.

## Example Output

```
110001: Valid PIN code. Postal circle/region: Delhi, Haryana, Punjab, Himachal Pradesh, Jammu & Kashmir, Ladakh. Known office: Connaught Place, New Delhi.
```

## Author

Shabd Vyas
