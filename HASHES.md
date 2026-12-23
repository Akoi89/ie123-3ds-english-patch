# Sizes and hashes

Sizes are in bytes, for version 6.0. Back to the [front page](README.md) or the [install guide](INSTALL.md).

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| Base game, encrypted CIA (v2.5.0), the dump to start from | 1,914,782,720 | abbc2603f7c1cabb07a33adcaf6d77aca214a403822ec2a6745c94cfe8494da2 |
| Base game after decrypting on the PC | 1,914,769,408 | varies, see the note below |
| Update, encrypted CIA (v1.4.0), the dump to start from | 9,855,936 | 21088b326ca4971d5b534114a463c332bb5cef758b7c3749d8cf004cd1f93c19 |
| Update after decrypting on the PC | 9,855,936 | varies, see the note below |
| IE123_EN_base.xdelta | 950,813,089 | a6ec31300ad167c2944d82aa97abe7d388a59b6e199a38f6f49441fcb5c63a8d |
| IE123_EN_base_jpvoices.xdelta | 717,967,911 | 4c75b16463d95aaf946ddf1c0d31f17534cadfe32918569349523f159922c979 |
| IE123_EN_update.xdelta | 4,862,563 | 81e5a6733a7f7353d68bcb4efde24fe99cd4ed8047ea332d691434f124a4d2eb |
| IE123_EN_update_jpvoices.xdelta | 4,862,523 | bd4a0e1e676ce26a30a97e6e249a0cde894f59de57354f54b7883a17190323d8 |
| Patched base, English voices (.cci) | 2,643,271,680 | 19fc79e847cce254331472c9fb58f6da7b07dae0c32786d592a4a22ff1c83568 |
| Patched base, Japanese voices (.cci) | 2,673,254,400 | d7e88cc758c50ea3a94084e77082690761550a57f451a2e0cb2215625bd9cde4 |
| Patched update, English voices (.cia) | 9,868,224 | e4f40ba7c13d96274e6ae8ff90cf7ec61918967501d809de7a55b0f0ff13314a |
| Patched update, Japanese voices (.cia) | 9,868,224 | 9697ad0184355045fa783f5aa8d56ed4aa793194822acab5a2c802a195937893 |
| Route 2, English voices, download: IE123_EN_update_v1.5.0.7z | 1,866,359,609 | 4c9250e09ac7072526987438ec8dc1485bfc271b2ba16a1d075ee8acbe24d32d |
| Route 2, Japanese voices, download: IE123_EN_update_v1.5.0_jpvoices.7z | 1,859,566,546 | 7d8fada3a0f4a1b5308fb060f616f3093732c337597e3b56f16224c5faeb53df |
| Route 2, English voices: IE123_EN_update_v1.5.0.cia | 2,643,104,704 | eae55e0bc4febd58828ff1faada4275c431c37c6fbc10a195e2078557d99e467 |
| Route 2, Japanese voices: IE123_EN_update_v1.5.0_jpvoices.cia | 2,672,985,024 | 6fcaaf32a0845e21780d27e86f77a505a8db8e5a8b2e0147a606042020ae2b81 |
| Route 3, real 3DS, English voices: IE123_EN_luma_base.zip | 2,041,881,032 | 078f51b501558d624e71981d38439b5e050fa6a6de6c4f53a0dc96986742be2f |
| Route 3, real 3DS, Japanese voices: IE123_EN_luma_base_jpvoices.zip | 1,669,505,809 | 185d0502c042ec35ec4d08f6adc785206a08c88d5180ab564d34d6ec098fc2d4 |
| Route 3, Azahar with the update, English voices: IE123_EN_luma_with_update.zip | 2,041,881,454 | 935d2acd36e87676527f554679dc4f7dc34ce26c608991fd8c900fb7149bb53c |
| Route 3, Azahar with the update, Japanese voices: IE123_EN_luma_with_update_jpvoices.zip | 1,669,506,234 | d2dc0d644a9bb59d3c59c5b153d6ec9da409a15b16b4aa2c03f2d2b9abe2fb8e |
| Route 1 for romhacking.net, English voices: IE123_EN_RHDN_v6.0.zip | 955,684,379 | c925ada3510040649ad3fd56095e6c8f608f4ca539a49c46636a2ce392886202 |
| Its readme on its own: IE123_EN_README_v6.0.txt | 20,942 | efdac3e86fdbab757a8cbc5107e6e92242a7ae982015268cb3d5fb72c2dd533a |

The rows down to the patched update files are for Route 1. The next eight are for Routes 2 and 3, and the last two are the romhacking.net copy of Route 1.

- The decrypted base file's hash won't match anyone else's, and that's expected. Two decrypts of the same CIA differ in a few bytes near the start of the file, and the patch is built to ignore them. Check the encrypted CIA instead, then let the patch tool do the rest. The output hash is the real check.
- The decrypted update works the same way. Its hash changes every time you decrypt it, even from the same CIA, so check the encrypted update's hash instead. The update patch takes either the encrypted or the decrypted update, and the output hash is the real check.
- The patched `.cci` is bigger than 2 GiB. Azahar opens it fine.

For Route 3, check the unzipped folder too. The big game file is `romfs\archive.fa`, the same in the base and with_update packs:


| Inside the pack | Size (bytes) | SHA-256 |
|---|---:|---|
| English voices, `romfs\archive.fa` | 2,017,780,078 | 9b9a4a1f5e47c0ae104f9f653bce498055508418f120ec81b8adc8fcbbd9e66f |
| Japanese voices, `romfs\archive.fa` | 2,060,496,001 | c87790fd62430a4c89e83e66f7a921a6125da3cb9acfcd7962e855598f5dfd16 |

Unzipped, the English packs are 1233 files and the Japanese packs 8 files. In bytes: English base pack 2,442,512,032, English with_update pack 2,442,512,032, Japanese base pack 2,069,025,171, Japanese with_update pack 2,069,025,171.

### Checking a file in Windows PowerShell

To check a file in Windows PowerShell:

```
(Get-Item .\yourfile.cci).Length
Get-FileHash .\yourfile.cci -Algorithm SHA256
```
