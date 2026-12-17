# csv-to-markdown-table

Convert a CSV file into a GitHub-flavored Markdown table.

## Features
- Escapes pipe characters in cells
- Optional row limit
- Works from file or stdin
- No external dependencies (Python 3.9+ standard library only)

## Usage

```bash
python3 csv_to_markdown_table.py data.csv --limit 20
python3 csv_to_markdown_table.py --help
```

## Tests

```bash
python3 -m unittest test_csv_to_markdown_table -v
```

## License

MIT
