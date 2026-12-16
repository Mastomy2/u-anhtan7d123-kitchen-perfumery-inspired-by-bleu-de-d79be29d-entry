# Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe

[![make.fun](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.svg)](https://make.fun/c/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/Mastomy2/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d-entry/rank.svg)](https://make.fun/c/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/Mastomy2/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d-entry/reward.svg)](https://make.fun/c/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)

An entry for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d): one short, simple DIY perfume recipe in grams, inspired by Bleu de Chanel, judged head to head.

## The recipe

A 30 g bottle at 20% perfume strength. Top: lemon 1.0 g, mint 0.4 g. Heart: grapefruit 1.2 g, ginger 0.6 g. Base: cedarwood 1.2 g, sandalwood 1.0 g, incense 0.6 g. That is 6.0 g of oils in 24.0 g of perfumer's alcohol, every weight readable on a 0.1 g kitchen scale.

The pyramid is built to blend, not just to list notes: a bright citrus-mint opening, a grapefruit-ginger heart that keeps the freshness going, and the heaviest layer in the base so the cedar, sandalwood and incense anchor the dry-down. Mint and incense, the two notes that take over a bottle, are kept at 0.4 g and 0.6 g. Mixing goes base, heart, top into the alcohol, then 14 days sealed in a cool, dark cupboard with daily shaking the first week, a coffee-filter strain if cloudy, and a specific patch test: a pea-size drop on the inner elbow, 24 hours, plus 12 hours off sun-exposed skin for the citrus.

## How it works

`main.py` checks the gram weights add up (6.0 g oils + 24.0 g alcohol = 30.0 g at 20%, base heaviest) and that the text fits the 1-800 character gate, then writes it to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`). No input, no network, no dependencies, writes only to the output directory.

```sh
OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
```
