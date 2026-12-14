
#!/usr/bin/env python3
"""
Wallet DAT Hash Extractor

Extract password hashes from supported cryptocurrency
wallet.dat files using bitcoin2john.py.

Usage:
    python wallet2hash.py wallet.dat
    python wallet2hash.py wallet.dat -o wallet.hash
"""

import argparse
import os
import subprocess
import sys


def extract_hash(wallet_file, output_file, extractor):

    if not os.path.isfile(wallet_file):
        print("[ERROR] Wallet file not found.")
        return False

    if not os.path.isfile(extractor):
        print("[ERROR] bitcoin2john.py not found.")
        return False

    try:
        result = subprocess.run(
            [sys.executable, extractor, wallet_file],
            capture_output=True,
            text=True,
            timeout=300
        )

        if result.returncode != 0:
            print("[ERROR] Hash extraction failed.")
            print(result.stderr)
            return False

        hashes = result.stdout.strip()

        if not hashes:
            print("[INFO] No hash extracted.")
            print("The wallet may be unencrypted or unsupported.")
            return False

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(hashes + "\n")

        print("[SUCCESS] Hash extracted.")
        print("[OUTPUT]", output_file)
        print("[INFO] Keep wallet files and private keys secure.")

        return True

    except subprocess.TimeoutExpired:
        print("[ERROR] Extraction timed out.")
        return False

    except Exception as e:
        print("[ERROR]", str(e))
        return False


def main():

    parser = argparse.ArgumentParser(
        description="Cryptocurrency Wallet DAT Hash Extractor"
    )

    parser.add_argument("wallet", help="Input wallet.dat file")

    parser.add_argument(
        "-o", "--output",
        help="Output hash file"
    )

    parser.add_argument(
        "--extractor",
        default=os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "bitcoin2john.py"
        ),
        help="Path to bitcoin2john.py"
    )

    args = parser.parse_args()

    output = args.output or args.wallet + ".hash"

    extract_hash(
        args.wallet,
        output,
        args.extractor
    )


if __name__ == "__main__":
    main()
