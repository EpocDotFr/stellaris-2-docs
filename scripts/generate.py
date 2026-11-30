from pathlib import Path
import logging
import re


logging.basicConfig(level=logging.INFO)

heading_2_regex = re.compile(r'^ *\*{2}(?P<text>.+)\*{2} *$', re.MULTILINE)
first_list_item_regex = re.compile(r'^(?!-)(?P<prev_line>.*)\r?\n(?P<first_item>-.*)', re.MULTILINE)
refs_regex = re.compile(r'\[ref=stellaris:(?P<target>[^]]+)](?P<text>.+?)\[ref]')


def run() -> None:
    root_dir = Path(__file__).parent.parent
    stellaris_dir = root_dir / 'stellaris'
    docs_dir = root_dir / 'docs'

    infos_dir = stellaris_dir / 'common/src/main/resources/data/stellaris/wiki/infos'

    for filename in infos_dir.glob('**/**.md'):
        logging.info(filename)

        with filename.open('r') as f:
            raw_content = f.read().strip().removeprefix('---').strip()

        raw_metadata, raw_content = [
            part.strip() for part in raw_content.split('---', maxsplit=1)
        ]

        metadata_items = [
            raw_met.split(':', 1) for raw_met in raw_metadata.splitlines()
        ]

        metadata = {
            met[0].strip(): met[1].strip() for met in metadata_items
        }

        dest_filename = Path(docs_dir, *filename.parts[-2:])

        dest_filename.parent.mkdir(parents=True, exist_ok=True)

        title = metadata.get('title')

        content = heading_2_regex.sub(r'## \g<text>', raw_content)
        content = first_list_item_regex.sub(r'\g<prev_line>\n\n\g<first_item>', content)
        content = refs_regex.sub(r'[\g<text>](../\g<target>.md)', content)

        with open(dest_filename, 'w') as f:
            f.write(f'# {title}\n\n{content}')


if __name__ == '__main__':
    run()
