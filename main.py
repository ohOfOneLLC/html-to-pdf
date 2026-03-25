#!/usr/bin/env python3
"""
HTML to PDF Converter
Converts HTML mockups to PDF files using Playwright (headless Chromium).
"""

import argparse
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright


def convert_html_to_pdf(input_file, output_file, page_size='Letter', print_background=True):
    """
    Convert an HTML file to PDF.
    
    Args:
        input_file: Path to input HTML file
        output_file: Path to output PDF file
        page_size: Page size (Letter, A4, Legal, etc.)
        print_background: Whether to print background graphics
    """
    # Convert to absolute path
    input_path = Path(input_file).resolve()
    
    if not input_path.exists():
        print(f"Error: Input file not found: {input_file}", file=sys.stderr)
        sys.exit(1)
    
    # Ensure output directory exists
    output_path = Path(output_file).resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    print(f"Converting {input_path} to PDF...")
    
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            
            # Load the HTML file
            page.goto(f'file://{input_path}')
            
            # Wait for page to be fully loaded
            page.wait_for_load_state('networkidle')
            
            # Generate PDF
            page.pdf(
                path=str(output_path),
                format=page_size,
                print_background=print_background,
                margin={
                    'top': '0',
                    'right': '0',
                    'bottom': '0',
                    'left': '0'
                }
            )
            
            browser.close()
        
        print(f"✓ Successfully created: {output_path}")
        
    except Exception as e:
        print(f"Error during conversion: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description='Convert HTML mockups to PDF files',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s mockup.html client-mockup.pdf
  %(prog)s index.html output.pdf --page-size A4
  %(prog)s design.html mockup.pdf --no-background
        """
    )
    
    parser.add_argument('input', help='Input HTML file')
    parser.add_argument('output', help='Output PDF file')
    parser.add_argument(
        '--page-size',
        default='Letter',
        choices=['Letter', 'Legal', 'Tabloid', 'Ledger', 'A0', 'A1', 'A2', 'A3', 'A4', 'A5', 'A6'],
        help='PDF page size (default: Letter)'
    )
    parser.add_argument(
        '--no-background',
        action='store_true',
        help='Disable printing background graphics'
    )
    
    args = parser.parse_args()
    
    convert_html_to_pdf(
        args.input,
        args.output,
        page_size=args.page_size,
        print_background=not args.no_background
    )


if __name__ == '__main__':
    main()
