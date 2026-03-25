# HTML to PDF Converter

A simple command-line tool to convert HTML mockups to PDF files using Playwright.

## Installation

1. **Install Python dependencies:**
```bash
pip install playwright
```

2. **Install Chromium browser:**
```bash
playwright install chromium
```

That's it! No additional system dependencies needed.

## Usage

### Basic usage:
```bash
python html2pdf.py input.html output.pdf
```

### With custom page size:
```bash
python html2pdf.py mockup.html client-mockup.pdf --page-size A4
```

### Without background graphics:
```bash
python html2pdf.py design.html output.pdf --no-background
```

## Options

- `input` - Input HTML file (required)
- `output` - Output PDF file (required)
- `--page-size` - Page size: Letter (default), A4, Legal, Tabloid, A0-A6
- `--no-background` - Disable printing background graphics

## Example

Try the included example:
```bash
python html2pdf.py example-mockup.html example-output.pdf
```

## Why Playwright?

- **Pixel-perfect rendering** - Uses real Chromium browser engine
- **Full CSS/JS support** - Modern web features work out of the box
- **Print backgrounds** - Includes gradients, colors, and images
- **Zero configuration** - Works immediately after installation

## Troubleshooting

If you get "playwright not found":
```bash
pip install playwright
playwright install chromium
```

If conversion fails, make sure your HTML file exists and has valid syntax.
