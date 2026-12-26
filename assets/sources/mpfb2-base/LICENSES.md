# MPFB2 generator and asset license evidence

Exact upstream archive: `mpfb2-source-232321450cb8f1090efb30dd70465c6749dc94d6.zip` (revision `232321450cb8f1090efb30dd70465c6749dc94d6`, SHA-256 `64f9ea2186a3f0a43a545f7cde9c90497bcb9b5f1d7140de2eee3e5e1769426f`). The archive itself preserves the upstream license texts byte-for-byte:

| Archive member | Bytes | SHA-256 | Scope stated upstream |
|---|---:|---|---|
| `LICENSE.md` | 3,188 | `5cefb60680cb9efd4550a2e65d719021cfbec9dad3658481d11d48ae863ce04d` | Summary: MPFB code is GPLv3+; bundled assets CC0-1.0; contains upstream opinion about output |
| `LICENSE.CODE.md` | 34,940 | `26c03bc049c15fc5b9e52d791a06f1a6bc32f89edc8f8c701ab0aadf66e85b82` | GNU GPL version 3, “or later” for the MPFB source code |
| `LICENSE.ASSETS.md` | 6,962 | `f6089cba01cb570a24712b41ab8a586ccd3cc5ef53dc266ca50b95c288956d2c` | CC0-1.0 statement for bundled graphical assets (base, targets, clothes, rigs, textures, etc.) |

The standalone `assets/sources/mpfb2-base/LICENSE.ASSETS.md` is the exact pinned bundled-asset license text. The generator program and the graphic data have distinct license classes. The output-license passage in upstream `LICENSE.md` is recorded only as the upstream project's opinion, not an independent legal conclusion. No other pack, texture, or external human asset is silently included in this base-generation route.
