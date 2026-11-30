from pathlib import Path
import logging


logging.basicConfig(level=logging.INFO)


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

        print(metadata)
        print(raw_content)

        break

if __name__ == '__main__':
    run()
