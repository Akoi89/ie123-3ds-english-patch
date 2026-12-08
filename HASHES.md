# Sizes and hashes

Sizes are in bytes. Back to the [front page](README.md) or the [install guide](INSTALL.md).

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| Base game, encrypted CIA (v2.5.0), the dump to start from | 1,914,782,720 | abbc2603f7c1cabb07a33adcaf6d77aca214a403822ec2a6745c94cfe8494da2 |
| Base game after decrypting on the PC | 1,914,769,408 | varies, see the note below |
| Update, encrypted CIA (v1.4.0), the dump to start from | 9,855,936 | 21088b326ca4971d5b534114a463c332bb5cef758b7c3749d8cf004cd1f93c19 |
| Update after decrypting on the PC | 9,855,936 | varies, see the note below |
| IE123_EN_base.xdelta | 950,012,538 | 38b9ff1db77b148f2e9df82b72630a62d0fcf4202acf998ca0cf23aba6310099 |
| IE123_EN_base_jpvoices.xdelta | 727,436,741 | 07210be7e1e55a7ce917474b2f931c1404c73f21787fa55810c7b60b261101b1 |
| IE123_EN_update.xdelta | 4,854,087 | 79446aa13a2368a554079d202ac002f6bb5ecc1ba3d11ff98497de30f301f918 |
| IE123_EN_update_jpvoices.xdelta | 4,854,082 | 2e4d0888c48e7cd4c7d7ba3f81bbe7867000a741b1fabb9161e351d4fcdf0a12 |
| Patched base, English voices (.cci) | 2,636,898,304 | d146c5d806213f4f9282d811806963a05c0bcd456b5e6d1263a52ba2c8adf83b |
| Patched base, Japanese voices (.cci) | 2,625,609,728 | a00a70a6e3bc74f9d1723caed4cb12b3c760b2178b16592b964f840efdf43f87 |
| Patched update, English voices (.cia) | 9,855,936 | 004179395a654ed7ae52c059bcf46b4c111f8cd1d866917ec3a11d0fe0c0e0dd |
| Patched update, Japanese voices (.cia) | 9,855,936 | 6826d62fcb978d12c7bdff707f15f45dccd1d95f20d05c0c968c94552c7a560e |
| Route 2, English voices, download: IE123_EN_update_v1.5.0.7z | 1,942,142,123 | 61d0e21a7eb61c3d570316426691768b27e414f3b814e52d8e5fd5736d0cb55c |
| Route 2, Japanese voices, download: IE123_EN_update_v1.5.0_jpvoices.7z | 1,936,946,363 | 31cd15cbd464af3c26eb01ed3a1fc83132a76646f04b7299085e381d2823debb |
| Route 2, English voices: IE123_EN_update_v1.5.0.cia | 2,636,731,328 | 2ebf41b71e9fc3532450a2d13a919091ad077999be4949117d95fc9aef5df1da |
| Route 2, Japanese voices: IE123_EN_update_v1.5.0_jpvoices.cia | 2,625,348,544 | 7a46f9d9bf61e7e6abe4d4ad05582b398583ccdcc4a83829824f64410b3a1014 |
| Route 3, real 3DS, English voices: IE123_EN_luma_base.zip | 2,041,850,113 | be4fcc600c70fb3b752d341ca85a1c7ea02041936ad2d9d2517a1dc84464c249 |
| Route 3, real 3DS, Japanese voices: IE123_EN_luma_base_jpvoices.zip | 1,679,504,855 | d994d20d52eaec8d1fe02f294fe9aecbb6f99b47673d1a8315bbcb548c5eb633 |
| Route 3, Azahar with the update, English voices: IE123_EN_luma_with_update.zip | 2,041,874,902 | 0a3f0bc5351ba6688511e557d322b2f89e5838c4242fe6b6bbcdfee0c6876b8d |
| Route 3, Azahar with the update, Japanese voices: IE123_EN_luma_with_update_jpvoices.zip | 1,679,505,141 | a16378423706e26eda94d9fc5a99eb2606291118737be8a105ea3d86803a4960 |

The rows down to the patched update files are for Route 1. The last eight are for Routes 2 and 3.

- The decrypted base file's hash won't match anyone else's, and that's expected. Two decrypts of the same CIA differ in a few bytes near the start of the file, and the patch is built to ignore them. Check the encrypted CIA instead, then let the patch tool do the rest. The output hash is the real check.
- The decrypted update works the same way. Its hash changes every time you decrypt it, even from the same CIA, so check the encrypted update's hash instead. The update patch takes either the encrypted or the decrypted update, and the output hash is the real check.
- The patched `.cci` is bigger than 2 GiB. Azahar opens it fine.

For Route 3, check the unzipped folder too. The big game file is `romfs\archive.fa`, the same in the base and with_update packs:

| Inside the pack | Size (bytes) | SHA-256 |
|---|---:|---|
| English voices, `romfs\archive.fa` | 2,011,472,248 | b1b7b061e2e8268fab50e4a4b1fd404a3e9b44ef28ab6ceb0789ff17b57eaf90 |
| Japanese voices, `romfs\archive.fa` | 2,013,242,696 | f2547a29e7800da37c39efd52f840b05c94b3d66158651d6307610d0328fc53b |

Unzipped, the English packs are 1,233 files and the Japanese packs 8 files. In bytes: English base pack 2,436,140,689, English with_update pack 2,436,140,748, Japanese base pack 2,021,708,353, Japanese with_update pack 2,021,708,412.

### Checking a file in Windows PowerShell

To check a file in Windows PowerShell:

```
(Get-Item .\yourfile.cci).Length
Get-FileHash .\yourfile.cci -Algorithm SHA256
```
