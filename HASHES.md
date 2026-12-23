# Sizes and hashes

Sizes are in bytes, for version 5.1. Back to the [front page](README.md) or the [install guide](INSTALL.md).

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| Base game, encrypted CIA (v2.5.0), the dump to start from | 1,914,782,720 | abbc2603f7c1cabb07a33adcaf6d77aca214a403822ec2a6745c94cfe8494da2 |
| Base game after decrypting on the PC | 1,914,769,408 | varies, see the note below |
| Update, encrypted CIA (v1.4.0), the dump to start from | 9,855,936 | 21088b326ca4971d5b534114a463c332bb5cef758b7c3749d8cf004cd1f93c19 |
| Update after decrypting on the PC | 9,855,936 | varies, see the note below |
| IE123_EN_base.xdelta | 951,239,985 | 4cf718ce4c6f13bb0addafa9fb4f24e4f0aa346ded0e408a1ec507c3dea7da31 |
| IE123_EN_base_jpvoices.xdelta | 728,864,675 | 183d479d67a65e82c4c46d77e2765312411925178ac0435708fa3bbf9f46158f |
| IE123_EN_update.xdelta | 4,862,454 | b8143ad8ea4922e983d4dbf6e256830767b86e49dee8e0c024b266d8b85dba21 |
| IE123_EN_update_jpvoices.xdelta | 4,862,496 | a5bf36188afbaebba0e3a48ae5639033a142f418e4dde80433bbfe69998c951b |
| Patched base, English voices (.cci) | 2,643,271,680 | b8c18f7d9cee267f2f9b372ad2d164a4623ff44332d11d7331a88cff62645f92 |
| Patched base, Japanese voices (.cci) | 2,673,254,400 | fa0f0d069270e5bb7602a4f0a747d908cd0c1d1d7e46f424de69ab2a214ec5c9 |
| Patched update, English voices (.cia) | 9,868,224 | ce2be5e8c2393f21b1a712314d0f917d658b5200988a6081e2508f8048a29b51 |
| Patched update, Japanese voices (.cia) | 9,868,224 | 4f352cb18b21c44d0dbedfd82588666a3e7b2e428e9201ad14eb7765fbc5d70a |
| Route 2, English voices, download: IE123_EN_update_v1.5.0.7z | 1,943,557,776 | bef5c85bb720b03223dd31ec383b911824d8b69098b1b31b9d7578585aa4b523 |
| Route 2, Japanese voices, download: IE123_EN_update_v1.5.0_jpvoices.7z | 1,961,437,296 | a1b229979da5fafe74cc627fe9ac0045394d2e064759cc5bc45abd1d323fb53f |
| Route 2, English voices: IE123_EN_update_v1.5.0.cia | 2,643,104,704 | b4857c52712ed111530f9026c27a3e1e9e7e414d48cea3d4080ff8df74e7cf3f |
| Route 2, Japanese voices: IE123_EN_update_v1.5.0_jpvoices.cia | 2,672,985,024 | ca2257438c206a6420baba79d8e527e226150e3f6502c1fe0f4571edda3c2122 |
| Route 3, real 3DS, English voices: IE123_EN_luma_base.zip | 2,042,856,895 | a63b822583f20aa480d488d1da413ce437dd00bab0a661ae21496432fbdc89c8 |
| Route 3, real 3DS, Japanese voices: IE123_EN_luma_base_jpvoices.zip | 1,680,873,555 | 4309f5f6d76bc92deb53069d45ca1e9facc6250edbd9c57b73dbe4f6991c3b0c |
| Route 3, Azahar with the update, English voices: IE123_EN_luma_with_update.zip | 2,042,857,363 | 55066826a6dedc617d75fc1ccc61436196e6aec2906f93b8c5385547a92691fb |
| Route 3, Azahar with the update, Japanese voices: IE123_EN_luma_with_update_jpvoices.zip | 1,680,874,026 | 40d1bdf4864451bfa0e2a3a721ef2a8b40ffd43e00cbe75b2f987305ec977c81 |
| Route 1 for romhacking.net, English voices: IE123_EN_RHDN_v5.1.zip | 956,110,465 | 316aa74c31f46abf4ce5637850f225941fb54689604ef5eddf735c98401fe9f9 |
| Its readme on its own: IE123_EN_README_v5.1.txt | 18,896 | 8d5027ff067979aa746e9ad4ea81e58c8f8e1fb2fffedc53112add679eb74822 |

The rows down to the patched update files are for Route 1. The next eight are for Routes 2 and 3, and the last two are the romhacking.net copy of Route 1.

- The decrypted base file's hash won't match anyone else's, and that's expected. Two decrypts of the same CIA differ in a few bytes near the start of the file, and the patch is built to ignore them. Check the encrypted CIA instead, then let the patch tool do the rest. The output hash is the real check.
- The decrypted update works the same way. Its hash changes every time you decrypt it, even from the same CIA, so check the encrypted update's hash instead. The update patch takes either the encrypted or the decrypted update, and the output hash is the real check.
- The patched `.cci` is bigger than 2 GiB. Azahar opens it fine.

For Route 3, check the unzipped folder too. The big game file is `romfs\archive.fa`, the same in the base and with_update packs:


| Inside the pack | Size (bytes) | SHA-256 |
|---|---:|---|
| English voices, `romfs\archive.fa` | 2,017,780,078 | 1f1c80b7c866b3801bc9f7ef4532cd7c0ef3363c5682729ba1c3879e2fa7679a |
| Japanese voices, `romfs\archive.fa` | 2,060,496,001 | 5af04998904d78da43e3b3dc9f27e5e9bf859fb4133847b75e887468b5315262 |

Unzipped, the English packs are 1233 files and the Japanese packs 8 files. In bytes: English base pack 2,442,511,450, English with_update pack 2,442,511,450, Japanese base pack 2,069,024,589, Japanese with_update pack 2,069,024,589.

### Checking a file in Windows PowerShell

To check a file in Windows PowerShell:

```
(Get-Item .\yourfile.cci).Length
Get-FileHash .\yourfile.cci -Algorithm SHA256
```
