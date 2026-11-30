# Stellaris 2 docs

Because docs of the Minecraft mod [Stellaris 2](https://github.com/st0x0ef/stellaris-2.0) should not solely be
accessible in-game.

[Read the docs](https://epocdotfr.github.io/stellaris-2-docs/)

## Prerequisites

  - Python >= 3.14
  - [Pipenv](https://pipenv.pypa.io/en/latest/)
  - Minecraft and the [IconExporter](https://www.curseforge.com/minecraft/mc-mods/iconexporter) mod

## Installation

  1. Clone this repo, including submodules (`--recurse-submodules`)
  2. `pipenv install`

## Usage

### Generating the docs

Extract and transform the documentation from the mod's files.

```shell
pipenv run generate
```

### Building the docs

Actually build the documentation from the generated files:

```shell
pipenv run zensical build
```

Alternatively, serving the docs locally with autoreload on change:

```shell
pipenv run zensical serve
```

### Exporting items

> TODO

## Credits

  - Stellaris 2 (including documentation contents) by [st0x0ef](https://github.com/st0x0ef) and [contributors](https://github.com/st0x0ef/stellaris-2.0/graphs/contributors) (MIT License)