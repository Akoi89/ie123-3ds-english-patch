# Sizes and hashes

Sizes are in bytes, for version 5. Back to the [front page](README.md) or the [install guide](INSTALL.md).

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| Base game, encrypted CIA (v2.5.0), the dump to start from | 1,914,782,720 | abbc2603f7c1cabb07a33adcaf6d77aca214a403822ec2a6745c94cfe8494da2 |
| Base game after decrypting on the PC | 1,914,769,408 | varies, see the note below |
| Update, encrypted CIA (v1.4.0), the dump to start from | 9,855,936 | 21088b326ca4971d5b534114a463c332bb5cef758b7c3749d8cf004cd1f93c19 |
| Update after decrypting on the PC | 9,855,936 | varies, see the note below |
| IE123_EN_base.xdelta | 951,240,765 | 5fcd50248778f2424fc90c3efaf5f0ab9f21ecae8d47524b5b48a7bf7a1775f6 |
| IE123_EN_base_jpvoices.xdelta | 728,628,106 | 866b5df8c5f900bb1e7f2aa24327475669b27c84c02d3b91ebb026ddfac9bf2d |
| IE123_EN_update.xdelta | 4,861,689 | 62c5a0d986a5c12b2a3e958f3c58d82bb1fa4b4f39291c547059ecc9d0c88f3e |
| IE123_EN_update_jpvoices.xdelta | 4,861,682 | ea9fc4c3457a00045627612d1fcc5e204fa3ac790e1ed31a4d3be1f1b6a11d86 |
| Patched base, English voices (.cci) | 2,643,271,680 | e52fe16740bb0667a0f78862b5c1707c36949220771b3931881407a2e99d7a32 |
| Patched base, Japanese voices (.cci) | 2,631,983,104 | a305c990eec827d56a18a14fee4ff19223497624d0e8029d81d7c54eb6da255e |
| Patched update, English voices (.cia) | 9,868,224 | e0eca13288bfec427215ab1fb4fba5d232b0ad7dea7dc94e313c1b0b8db8f63e |
| Patched update, Japanese voices (.cia) | 9,868,224 | 024461e8ba422a14cc126613942b929daf7c41b7d51f1f8a468c17eee3731dd5 |
| Route 2, English voices, download: IE123_EN_update_v1.5.0.7z | 1,943,582,509 | 8b6d1e8b321c0d655ce1db7a6fe57da33c4542a6a3b02d93c2c29aa42cd76f02 |
| Route 2, Japanese voices, download: IE123_EN_update_v1.5.0_jpvoices.7z | 1,934,630,718 | 796ae0e2830fa8583ce3330a7b529cf01d23c3a770db9f493da82c732d07f000 |
| Route 2, English voices: IE123_EN_update_v1.5.0.cia | 2,643,104,704 | 489e456129427c44a1aaf21e06e6c81054d6027be1d8c2151949a9842270aedd |
| Route 2, Japanese voices: IE123_EN_update_v1.5.0_jpvoices.cia | 2,631,717,824 | b46ab30ad39b011bb45451e1e8748f1555a429147da09abeafb769774cc43991 |
| Route 3, real 3DS, English voices: IE123_EN_luma_base.zip | 2,042,872,128 | 1e53958120420fb61cd2b158fade617372a95277f16c10db0d1e88b6c7db124d |
| Route 3, real 3DS, Japanese voices: IE123_EN_luma_base_jpvoices.zip | 1,680,532,565 | d5b325d04480d62bfc8aa277513e1438208ba33bb00b6944afe2dda2ab47fb33 |
| Route 3, Azahar with the update, English voices: IE123_EN_luma_with_update.zip | 2,042,872,606 | 983df11ee999aa58a06775466faa0655892ab39b4337b042aee983601c814f67 |
| Route 3, Azahar with the update, Japanese voices: IE123_EN_luma_with_update_jpvoices.zip | 1,680,533,043 | 8c0957eda3b69cf6b56e9fa51d2bae4b66c6cd08315b9798b26443773a6893c9 |

The rows down to the patched update files are for Route 1. The last eight are for Routes 2 and 3.

- The decrypted base file's hash won't match anyone else's, and that's expected. Two decrypts of the same CIA differ in a few bytes near the start of the file, and the patch is built to ignore them. Check the encrypted CIA instead, then let the patch tool do the rest. The output hash is the real check.
- The decrypted update works the same way. Its hash changes every time you decrypt it, even from the same CIA, so check the encrypted update's hash instead. The update patch takes either the encrypted or the decrypted update, and the output hash is the real check.
- The patched `.cci` is bigger than 2 GiB. Azahar opens it fine.

For Route 3, check the unzipped folder too. The big game file is `romfs\archive.fa`, the same in the base and with_update packs:

<!-- TODO: archive.fa sizes, hashes and unzipped pack figures were not in MEASURED_r3.txt; measure them from the final packs and fill in before publishing. -->

| Inside the pack | Size (bytes) | SHA-256 |
|---|---:|---|
| English voices, `romfs\archive.fa` | TBD | TBD |
| Japanese voices, `romfs\archive.fa` | TBD | TBD |

Unzipped, the English packs are TBD files and the Japanese packs TBD files. In bytes: English base pack TBD, English with_update pack TBD, Japanese base pack TBD, Japanese with_update pack TBD.

### Checking a file in Windows PowerShell

To check a file in Windows PowerShell:

```
(Get-Item .\yourfile.cci).Length
Get-FileHash .\yourfile.cci -Algorithm SHA256
```
