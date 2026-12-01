"""Validate Spanish resource coverage and positional format arguments."""
import re
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / 'app/src/main/res'
FORMAT = re.compile(r'%(?:(\d+)\$)?[-#+ 0,(]*\d*(?:\.\d+)?([a-zA-Z%])')


def strings(directory):
    result = {}
    for path in sorted(directory.glob('*.xml')):
        for item in ET.parse(path).getroot().findall('string'):
            name = item.attrib['name']
            if name in result:
                raise AssertionError(f'Duplicate resource: {name}')
            result[name] = ''.join(item.itertext())
    return result


def placeholders(text):
    return sorted((index, kind) for index, kind in FORMAT.findall(text)
                  if kind not in ('%', 'n'))


def main():
    defaults = strings(RES / 'values')
    spanish = strings(RES / 'values-es')
    for name, text in spanish.items():
        assert name in defaults, f'Missing default for {name}'
        assert placeholders(text) == placeholders(defaults[name]), f'Format mismatch: {name}'
        assert not re.search(r'[\u4e00-\u9fff]', text), f'Chinese text in Spanish: {name}'
    for path in (RES / 'values').glob('strings_*.xml'):
        for item in ET.parse(path).getroot().findall('string'):
            assert item.attrib['name'] in spanish, f'Missing Spanish: {item.attrib["name"]}'
    print(f'Validated {len(spanish)} Spanish strings and matching format arguments.')


if __name__ == '__main__':
    main()
