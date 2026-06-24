#!/usr/bin/env python3
"""Simple Rolling Code Analyzer and Predictor for Sub-GHz captures"""
import re
import sys

def analyze_subs(files):
    codes = []
    for f in files:
        with open(f) as fh:
            data = fh.read()
            matches = re.findall(r'Key: (0x[0-9A-Fa-f]+)', data)
            codes.extend(matches)
    print('Captured codes:', codes)
    if len(codes) > 1:
        print('Possible pattern or next code prediction logic here - extend for specific protocol')
    # Add your brute or ML predictor

if __name__ == '__main__':
    if len(sys.argv) > 1:
        analyze_subs(sys.argv[1:])
    else:
        print('Usage: python rolling_code_analyzer.py file1.sub file2.sub ...')