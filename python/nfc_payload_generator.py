#!/usr/bin/env python3
"""NFC Payload and UID Generator for Flipper Ultimate Hacking"""
import sys

def create_custom_nfc(uid, output):
    content = f'''Filetype: Flipper NFC device
Version: 2
Device type: NTAG215
UID: {uid}
ATQA: 00 44
SAK: 00
# Customize pages for data or auth bypass
Page 0: {uid[:8]}
# Full structure - expand for Mifare Classic dumps or Amiibo
'''
    with open(output, 'w') as f:
        f.write(content)
    print(f'Created {output} with UID {uid}')

if __name__ == '__main__':
    if len(sys.argv) > 2:
        create_custom_nfc(sys.argv[1], sys.argv[2])
    else:
        print('Usage: python nfc_payload_generator.py <UID_HEX> <output.nfc>')