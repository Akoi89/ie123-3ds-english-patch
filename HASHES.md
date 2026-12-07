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
| IE123_EN_update.xdelta | 4,854,137 | fec768e3b4414cb1898faa6ce8ba623204a428f925bff92bc248feb8b8bb6137 |
| IE123_EN_update_jpvoices.xdelta | 4,854,086 | e38c43f57f9f900354f872f4b0d01be933c757fe4cfdff035725a31913f45ddc |
| Patched base, English voices (.cci) | 2,636,898,304 | d146c5d806213f4f9282d811806963a05c0bcd456b5e6d1263a52ba2c8adf83b |
| Patched base, Japanese voices (.cci) | 2,625,609,728 | a00a70a6e3bc74f9d1723caed4cb12b3c760b2178b16592b964f840efdf43f87 |
| Patched update, English voices (.cia) | 9,855,936 | 64e764d7c3708e5b72b96be34b5012c0c75c6f184b6de9ee989e599300da1496 |
| Patched update, Japanese voices (.cia) | 9,855,936 | e8c4028a41493827ae9cfd27b59311967a2ea91196b5a8120978d2012d5c503f |
| Route 2, English voices, download: IE123_EN_update_v1.5.0.7z | 1,942,146,003 | 4a16a4cd9f472f297982c490988f8d6108d6dbdbe657fdbc842f95785f061d55 |
| Route 2, Japanese voices, download: IE123_EN_update_v1.5.0_jpvoices.7z | 1,936,956,757 | 96b1b890625d973fecbc9355bf0591317974f2ef91e5861d3bd64cf75826fb15 |
| Route 2, English voices: IE123_EN_update_v1.5.0.cia | 2,636,731,328 | 5bbad66cfe730333a5d3e6b89897f27382facbb9e61f93db3d2c04894eb1c978 |
| Route 2, Japanese voices: IE123_EN_update_v1.5.0_jpvoices.cia | 2,625,348,544 | bd52784633c922e57e8992d97fd5efbdbec00d2072986d4855c7ab9d55ca684a |
| Route 3, English voices: IE123_EN_luma_with_update.zip | 2,041,874,902 | 0a3f0bc5351ba6688511e557d322b2f89e5838c4242fe6b6bbcdfee0c6876b8d |
| Route 3, Japanese voices: IE123_EN_luma_with_update_jpvoices.zip | 1,679,505,141 | a16378423706e26eda94d9fc5a99eb2606291118737be8a105ea3d86803a4960 |

The rows down to the patched update files are for Route 1. The last six are for Routes 2 and 3.

- The decrypted base file's hash won't match anyone else's, and that's expected. Two decrypts of the same CIA differ in a few bytes near the start of the file, and the patch is built to ignore them. Check the encrypted CIA instead, then let the patch tool do the rest. The output hash is the real check.
- The decrypted update works the same way. Its hash changes every time you decrypt it, even from the same CIA, so check the encrypted update's hash instead. The update patch takes either the encrypted or the decrypted update, and the output hash is the real check.
- The patched `.cci` is bigger than 2 GiB. Azahar opens it fine.

For Route 3, check the unzipped folder too. The big game file is `romfs\archive.fa`:

| Inside the pack | Size (bytes) | SHA-256 |
|---|---:|---|
| English voices, `romfs\archive.fa` | 2,011,472,248 | b1b7b061e2e8268fab50e4a4b1fd404a3e9b44ef28ab6ceb0789ff17b57eaf90 |
| Japanese voices, `romfs\archive.fa` | 2,013,242,696 | f2547a29e7800da37c39efd52f840b05c94b3d66158651d6307610d0328fc53b |

The unzipped English pack is 1,233 files and 2,436,140,748 bytes. The unzipped Japanese pack is 8 files and 2,021,708,412 bytes.

### Checking a file in Windows PowerShell

To check a file in Windows PowerShell:

```
(Get-Item .\yourfile.cci).Length
Get-FileHash .\yourfile.cci -Algorithm SHA256
```
