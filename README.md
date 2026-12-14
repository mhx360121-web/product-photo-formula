# The Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/mhx360121-web/product-photo-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/mhx360121-web/product-photo-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

An entry for **The Product Photo Prompt Formula** on make.fun: a
fill-in AI image prompt template for studio e-commerce product
photos, plus one filled example.

> TEMPLATE: Studio photo of [product, material, color] on [surface/background], [angle], [lens]mm, [lighting], [style], [aspect ratio], centered, generous negative space, ultra-sharp, true colors, soft shadow, negative: [blur, props, text, watermark, distorted logo]. EXAMPLE: Studio photo of a matte sage ceramic mug on seamless warm-white backdrop, 45-degree three-quarter view, 85mm, large softbox left plus white fill card right, minimalist e-commerce style, 4:5 portrait, centered, generous negative space, ultra-sharp, true colors, soft shadow, negative: blur, props, text, watermark, distorted logo.

## How to use it

Swap each bracketed slot for your product, keep the quality tail
(centered, negative space, true colors, soft shadow) and the
negative prompt, and the same formula covers a whole catalog. The
mug example shows the exact level of specificity that works.

## Run

```sh
python3 main.py
```

Pure standard-library Python. The script validates the formula
(780 characters at most, under 120 words, all slots present) and
writes it to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (default
`/output`), printing the character and word counts.

## License

MIT. See [LICENSE](LICENSE).
