# Dev Toolkit

A comprehensive CLI toolkit for everyday developer tasks.

## Features

- **JSON Tools**: Format, validate, extract keys, and diff JSON files
- **Text Tools**: Count, replace, trim, change case, deduplicate, sort text
- **File Tools**: Batch rename, find, calculate size, directory tree, clean temp files
- **Hash Tools**: Generate MD5/SHA1/SHA256/SHA512 hashes, verify integrity
- **Time Tools**: Current time, timezone conversion, time diff, formatting
- **Color Tools**: Convert between HEX, RGB, and HSL color formats
- **Template Engine**: Simple template rendering with filters
- **Statistics**: Mean, median, mode, standard deviation, correlation, regression
- **Encoding**: Base64, URL, HTML encoding/decoding, ROT13
- **CSV Tools**: Read, write, filter, sort, summarize CSV data
- **Markdown Tools**: Generate TOC, extract headings/links/code blocks
- **Security**: Password generation/strength check, token generation, sanitization
- **Data Structures**: Stack, Queue, LinkedList, BinaryTree
- **Validators**: Email, URL, IP, semver, phone number, hex color
- **Network**: Port check, DNS resolution, HTTP GET, ping
- **Progress Bar**: Terminal progress bar with ETA and spinner

## Installation

```bash
pip install dev-toolkit
```

## Quick Start

```bash
# Format JSON
devtool json format data.json --indent 4 --sort-keys

# Count text statistics
devtool text count document.txt

# Find files recursively
devtool file find . --pattern "*.py" --recursive

# Generate SHA256 hash
devtool hash sha256 file.txt

# Convert color
devtool color "#ff6600"

# Generate a strong password
devtool hash sha256 --text "hello"
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see [LICENSE](LICENSE) for details.
