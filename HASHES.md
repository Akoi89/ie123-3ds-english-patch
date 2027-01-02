# Sizes and hashes

Sizes are in bytes, for version 6.1. Back to the [front page](README.md) or the [install guide](INSTALL.md).

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| Base game, encrypted CIA (v2.5.0), the dump to start from | 1,914,782,720 | abbc2603f7c1cabb07a33adcaf6d77aca214a403822ec2a6745c94cfe8494da2 |
| Base game after decrypting on the PC | 1,914,769,408 | varies, see the note below |
| Update, encrypted CIA (v1.4.0), the dump to start from | 9,855,936 | 21088b326ca4971d5b534114a463c332bb5cef758b7c3749d8cf004cd1f93c19 |
| Update after decrypting on the PC | 9,855,936 | varies, see the note below |
| IE123_EN_base.xdelta | 950,866,467 | 28842d1b2bb907e17e18c2abcfb52da15d4f4410ae3e451f8b1a95aab5746902 |
| IE123_EN_base_jpvoices.xdelta | 718,008,232 | 2c06693d8f6490eef494aa6b49a0bf7a7b1988747260123ed110392bf3c16c55 |
| IE123_EN_update.xdelta | 4,862,658 | 91e06d8dbe08c12ecd826243c304ff0666dba44cb14b596dac4c3d4ec3e0b293 |
| IE123_EN_update_jpvoices.xdelta | 4,862,516 | 173973744cd90ddbd057300184ad6b377259b086abd75967092ddc24851263b8 |
| Patched base, English voices (.cci) | 2,643,271,680 | c4b9248892b582c665f223e84b8887264304d854d7cb6d800f262241c5018b8d |
| Patched base, Japanese voices (.cci) | 2,673,254,400 | 80b937fb3dce23adc9f48449d9cf4cb32065cab388b0427327e7d7e14222d0ed |
| Patched update, English voices (.cia) | 9,868,224 | 0f1da06a33405f2772d6314652f0196d21e5db41afbe72cdc53293ff23c15646 |
| Patched update, Japanese voices (.cia) | 9,868,224 | 4f288cf7f3c65b71f8e0b41c411721ac86b25d52388c97daa3ce18eb4ee5149d |
| Route 2, English voices, download: IE123_EN_update_v1.5.0.7z | 1,866,399,843 | f7fb0c34210e26aea843288a23c3e888621e43636cfde5bc4460b35745030ac8 |
| Route 2, Japanese voices, download: IE123_EN_update_v1.5.0_jpvoices.7z | 1,859,644,769 | c38b6e000685a44380ad5d6db760f2ffc58bc47348597c2ce7f3e404c7bfee87 |
| Route 2, English voices: IE123_EN_update_v1.5.0.cia | 2,643,104,704 | 8121d51d2856a85740a2a3a8143d3d6cb35e820e01979b44c60ff7ea84fcd2f8 |
| Route 2, Japanese voices: IE123_EN_update_v1.5.0_jpvoices.cia | 2,672,985,024 | fc94cb806c1cad2290f81b923004089ce8e51b31acf81183b7df3b410ed0c78c |
| Route 3, real 3DS, English voices: IE123_EN_luma_base.zip | 2,041,985,677 | 14216fa2520af379c47b16419bc1a060b961df915a4067437b0c263855e83856 |
| Route 3, real 3DS, Japanese voices: IE123_EN_luma_base_jpvoices.zip | 1,669,553,126 | 4b7352d86a2ee1de2794aee3f01ca87d7be839be6d9b74a089cae1f0f8910b78 |
| Route 3, Azahar with the update, English voices: IE123_EN_luma_with_update.zip | 2,041,986,091 | 128f57325b65735625f39e470479a80261b392a362e8d7a2bf90d6996ea0d93d |
| Route 3, Azahar with the update, Japanese voices: IE123_EN_luma_with_update_jpvoices.zip | 1,669,553,542 | f497cdbf380615ff30886aa39882b4074104ee39e74ff3221e06b5db1528c152 |
| Route 1 for romhacking.net, English voices: IE123_EN_RHDN_v6.1.zip | 955,737,819 | dfea933b57689ae2c99919c7f25fb5bad1a64d4eeb2ba981be3988f127276986 |
| Its readme on its own: IE123_EN_README_v6.1.txt | 20,818 | fda4e57957f78acbbebcd2e276a6f02bc29091987e1084cd78a14f8ae9af4ee6 |

The rows down to the patched update files are for Route 1. The next eight are for Routes 2 and 3, and the last two are the romhacking.net copy of Route 1.

- The decrypted base file's hash won't match anyone else's, and that's expected. Two decrypts of the same CIA differ in a few bytes near the start of the file, and the patch is built to ignore them. Check the encrypted CIA instead, then let the patch tool do the rest. The output hash is the real check.
- The decrypted update works the same way. Its hash changes every time you decrypt it, even from the same CIA, so check the encrypted update's hash instead. The update patch takes either the encrypted or the decrypted update, and the output hash is the real check.
- The patched `.cci` is bigger than 2 GiB. Azahar opens it fine.

For Route 3, check the unzipped folder too. The big game file is `romfs\archive.fa`, the same in the base and with_update packs:


| Inside the pack | Size (bytes) | SHA-256 |
|---|---:|---|
| English voices, `romfs\archive.fa` | 2,017,780,078 | 9df0884117a659eb2d4d91340743473a9852e27d0c565d77e53e89dc97c3333b |
| Japanese voices, `romfs\archive.fa` | 2,060,496,001 | a12d80ce56fd81cbaa1a17e5c7bb22c4de1d4dc2c7f2ebb317a8c107ac26fde1 |

Unzipped, the English packs are 1233 files and the Japanese packs 8 files. In bytes: English base pack 2,442,512,032, English with_update pack 2,442,512,032, Japanese base pack 2,069,025,171, Japanese with_update pack 2,069,025,171.

### Checking a file in Windows PowerShell

To check a file in Windows PowerShell:

```
(Get-Item .\yourfile.cci).Length
Get-FileHash .\yourfile.cci -Algorithm SHA256
```
