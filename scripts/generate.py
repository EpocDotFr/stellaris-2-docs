from shutil import copytree
from pathlib import Path
import logging
import json
import re


logging.basicConfig(level=logging.INFO)

heading_2_regex = re.compile(r'^ *\*{2}(?P<text>.+?)[ :]*\*{2}[ :]*$', re.MULTILINE)
heading_2_alt_regex = re.compile(r'^ *(?P<text>\w+) *: *$', re.MULTILINE)
first_list_item_regex = re.compile(r'^(?!-)(?P<prev_line>.*)\r?\n(?P<first_item>-.*)', re.MULTILINE)
refs_regex = re.compile(r'\[ref=stellaris:(?P<target>[^]]+)](?P<text>.+?)\[ref]')
images_regex = re.compile(r'\[image=stellaris:textures/(?P<target>[^ \]]+)(?P<params>[^]]*)]')
items_icon_only_regex = re.compile(r'\[item=[^\]]*\bonlyIcon\b[^\]]*\]')
extra_lines_regex = re.compile(r'\n{3,}')
tooltips_regex = re.compile(r'\[tl=(?P<key>[^]]+)](?P<text>.+?)\[tl]')
items_regex = re.compile(r'\[item=[^\]]*\]')
entities_regex = re.compile(r'\[entity=[^\]]*\]')

translations = {}


def replace_image(match: re.Match) -> str:
    groups = match.groupdict()

    target = groups.get('target')

    ret = '![](../images/{}.png)'.format(
        target if target.startswith('gui/') else target.removeprefix('wiki/')
    )

    raw_params = groups.get('params', '').strip()

    params_items = [
        raw_param.split('=', 1) for raw_param in raw_params.split(' ')
    ]

    params = {
        param[0].strip(): param[1].strip() if len(param) > 1 else None for param in params_items
    }

    attributes = []

    for key, value in params.items():
        if key in ('width', 'height'):
            attributes.append(f'{key}="{value}"')
        elif key in ('left', 'center', 'right'):
            attributes.append(f'align={key}')

    if attributes:
        ret += '{ ' + ' '.join(attributes) + ' }'

    return ret


def replace_ref(match: re.Match) -> str:
    groups = match.groupdict()

    text = groups.get('text')
    target = groups.get('target', '').replace('_', '-')

    return f'[{text}](../{target}.md)'


def replace_tooltip(match: re.Match) -> str:
    groups = match.groupdict()

    key = translations.get(groups.get('key'))
    text = groups.get('text')

    return f'<abbr title="{key}">{text}</abbr>'


def run() -> None:
    global translations

    root_dir = Path(__file__).parent.parent
    stellaris_dir = root_dir / 'stellaris'
    docs_dir = root_dir / 'docs'

    resources_dir = stellaris_dir / 'common/src/main/resources'
    translations_dir = resources_dir / 'assets/stellaris/lang'
    wiki_assets_dir = resources_dir / 'assets/stellaris/textures/wiki'
    gui_textures_dir = resources_dir / 'assets/stellaris/textures/gui'
    infos_dir = resources_dir / 'data/stellaris/wiki/infos'

    with (translations_dir / 'en_us.json').open('r') as f:
        translations = json.load(f)

    copytree(wiki_assets_dir, docs_dir / 'images', dirs_exist_ok=True)

    for gui_texture in gui_textures_dir.glob('*.png'):
        gui_texture.copy_into(docs_dir / 'images/gui')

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
        content = heading_2_alt_regex.sub(r'## \g<text>', content)
        content = first_list_item_regex.sub(r'\g<prev_line>\n\n\g<first_item>', content)
        content = refs_regex.sub(replace_ref, content)
        content = images_regex.sub(replace_image, content)
        content = items_icon_only_regex.sub('', content)
        content = tooltips_regex.sub(replace_tooltip, content)
        content = items_regex.sub('', content)
        content = entities_regex.sub('', content)
        content = extra_lines_regex.sub('\n\n', content)

        with open(str(dest_filename).replace('_', '-'), 'w') as f:
            f.write(f'# {title}\n\n{content.strip()}')


if __name__ == '__main__':
    run()
