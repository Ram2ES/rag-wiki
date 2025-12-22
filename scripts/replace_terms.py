"""
Script to replace Marvel terms with fictional equivalents
"""
import json
import re
from pathlib import Path
from typing import Dict, List, Tuple


def load_terms_map(map_file: str) -> Dict:
    """Load the terms mapping from JSON file"""
    with open(map_file, 'r', encoding='utf-8') as f:
        return json.load(f)


def build_replacement_dict(terms_map: Dict) -> List[Tuple[str, str]]:
    """
    Build a flat list of (original, replacement) tuples from the terms map.
    Returns list sorted by length (longest first) to avoid partial replacements.
    """
    replacements = []

    for category, items in terms_map['categories'].items():
        for original, replacement in items.items():
            replacements.append((original, replacement))

    # Sort by length (longest first) to replace longer phrases before shorter ones
    # This prevents issues like replacing "Iron" in "Iron Man" before "Iron Man" itself
    replacements.sort(key=lambda x: len(x[0]), reverse=True)

    return replacements


def replace_terms(text: str, replacements: List[Tuple[str, str]], case_sensitive: bool = False) -> str:
    """
    Replace all occurrences of terms in the text.
    Uses word boundaries to avoid partial word replacements.
    """
    result = text

    for original, replacement in replacements:
        # For single words, use word boundaries
        # For phrases, use lookahead/lookbehind to match word boundaries
        if ' ' in original or '-' in original or "'" in original:
            # For phrases, match at word boundaries but allow internal spaces/hyphens
            pattern = r'\b' + re.escape(original) + r'\b'
        else:
            # For single words
            pattern = r'\b' + re.escape(original) + r'\b'

        if case_sensitive:
            result = re.sub(pattern, replacement, result)
        else:
            result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)

    return result


def process_file(input_file: Path, output_file: Path, replacements: List[Tuple[str, str]]):
    """Process a single file and save the result"""
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace terms
    new_content = replace_terms(content, replacements)

    # Save to output
    output_file.parent.mkdir(parents=True, exist_ok=True)
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(new_content)

    print(f"Processed: {input_file.name} -> {output_file.name}")


def process_directory(input_dir: Path, output_dir: Path, terms_map_file: str):
    """Process all text files in a directory"""
    terms_map = load_terms_map(terms_map_file)
    replacements = build_replacement_dict(terms_map)

    print(f"Loaded {len(replacements)} term replacements")
    print(f"Processing files from {input_dir} to {output_dir}")

    # Process all .txt and .md files
    for file_path in input_dir.glob('*.txt'):
        output_file = output_dir / file_path.name
        process_file(file_path, output_file, replacements)

    for file_path in input_dir.glob('*.md'):
        output_file = output_dir / file_path.name
        process_file(file_path, output_file, replacements)


if __name__ == '__main__':
    import sys

    if len(sys.argv) < 3:
        print("Usage: python replace_terms.py <input_dir> <output_dir> [terms_map.json]")
        sys.exit(1)

    input_dir = Path(sys.argv[1])
    output_dir = Path(sys.argv[2])
    terms_map_file = sys.argv[3] if len(sys.argv) > 3 else 'terms_map.json'

    if not input_dir.exists():
        print(f"Error: Input directory {input_dir} does not exist")
        sys.exit(1)

    process_directory(input_dir, output_dir, terms_map_file)
    print("\nProcessing complete!")
