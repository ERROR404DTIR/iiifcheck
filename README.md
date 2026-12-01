# IIIFCheck

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-none-16A34A) ![License](https://img.shields.io/badge/license-MIT-blue)

<p align="center"><img src="assets/banner.svg" alt="IIIFCheck animated banner" width="100%"></p>

IIIFCheck is a local preflight for digital-collection manifests. It checks the structure of IIIF Presentation API 2 and 3 JSON without fetching remote images or services.

## Features
- Detects Presentation API 2 versus 3 manifests.
- Checks manifest identifiers, sequences/items and canvas structure.
- Validates positive canvas dimensions and duplicate canvas identifiers.
- Reports all findings as JSON or readable terminal output.

## Quick start
Python 3.10+; Python standard library only.

```bash
python3 main.py manifest.json
python3 main.py manifest.json --json
python3 main.py --self-test
python3 -m unittest discover -s tests -v
```

## Input and output
Pass a local IIIF manifest JSON file. The report includes the detected API generation, canvas count, validity and actionable issues.

## Scope
This is a structural preflight, not a complete JSON-LD or remote-service validator. It does not download image services or follow external URLs.

## Layout
- `main.py` - command-line application.
- `tests/test_main.py` - synthetic regression tests.
- `assets/banner.svg` - lightweight animated project graphic.
- `.github/workflows/tests.yml` - automated test workflow.

## Contributing
Include a small synthetic fixture and an expected result with bug reports. Keep processing local and add regression tests for new behavior.

## License
MIT. See [LICENSE](LICENSE).

More projects and notes: [error404dt.ir](https://error404dt.ir).
