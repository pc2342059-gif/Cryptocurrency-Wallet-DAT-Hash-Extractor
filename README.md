# Cryptocurrency Wallet DAT Hash Extractor

A lightweight Python utility for extracting password hashes from supported cryptocurrency wallet.dat files.

## Supported Wallet Types

- Bitcoin Core wallet.dat
- Compatible Litecoin wallet.dat files
- Compatible Dogecoin wallet.dat files
- Berkeley DB-based cryptocurrency wallets

Support depends on wallet format and encryption structure.

## Features

- Simple command-line interface.
- Extract hashes from supported encrypted wallet files.
- Export extracted hashes to a separate file.
- Compatible with John the Ripper workflows.
- No need to upload wallet files to an online server.

## Requirements

- Python 3.8+
- bitcoin2john.py from John the Ripper Jumbo

## Installation

Clone this repository:

```bash
git clone https://github.com/YOUR_USERNAME/wallet-dat-hash-extractor.git
cd wallet-dat-hash-extractor
```

## Usage

```bash
python wallet2hash.py wallet.dat
```

Specify an output filename:

```bash
python wallet2hash.py wallet.dat -o extracted.hash
```

## Password Recovery

After extracting a compatible password hash, you can use password auditing tools such as John the Ripper or Hashcat to test password candidates.

If you need help recovering access to an encrypted cryptocurrency wallet, visit:

**[Wallet DAT File Resources](https://www.walletdatfile.com/)**

Explore wallet.dat information, downloads, tutorials, and password recovery resources.

## Security Notice

- Only process wallet files you own or are authorized to analyze.
- Never publish real wallet.dat files containing private keys.
- Never upload valuable wallet files to public repositories.
- Keep extracted hashes private because they can be used in offline password attacks.

## Disclaimer

This project is intended for educational, research, and legitimate wallet recovery purposes.
