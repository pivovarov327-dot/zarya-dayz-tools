# Zarya DayZ Developer Tools

A small, independent toolkit for DayZ server administrators and mod developers. The initial release provides a read-only JSON configuration validator. It does not contain Project Zarya's private server configurations or proprietary mod code.

## Quick start

Requires Python 3.9 or newer; no external dependencies.

```sh
python validate_json.py examples
python validate_json.py path/to/server/configs
python -m unittest discover -s tests -v
```

The validator recursively scans `.json` files in directories, reports syntax errors, duplicate object keys and non-standard numeric constants. It accepts UTF-8 with or without a BOM and returns exit code 1 if any validation fails. It never writes to the input files.

**Limitations:** JSON syntax validation is not DayZ schema validation. A valid JSON file can still contain invalid class names, incompatible settings or incorrect game logic. Test changes on a separate server before deployment.

## Roadmap

Possible future additions: configurable schema checks, stash configuration analysis, and trader economy diagnostics. These are not implemented yet.

## Contributing

Issues and pull requests with reproducible examples and tests are welcome. Never publish credentials, player data, private mod source or production server configuration. Use synthetic examples instead.

## License

MIT (see LICENSE). Independent community project; not affiliated with Bohemia Interactive.
