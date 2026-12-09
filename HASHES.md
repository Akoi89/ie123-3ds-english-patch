# Sizes and hashes

Sizes are in bytes, for tester build 3.1. Back to the [front page](README.md) or the [install guide](INSTALL.md).

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| Base game, encrypted CIA (v2.5.0), the dump to start from | 1,914,782,720 | abbc2603f7c1cabb07a33adcaf6d77aca214a403822ec2a6745c94cfe8494da2 |
| Base game after decrypting on the PC | 1,914,769,408 | varies, see the note below |
| Update, encrypted CIA (v1.4.0), the dump to start from | 9,855,936 | 21088b326ca4971d5b534114a463c332bb5cef758b7c3749d8cf004cd1f93c19 |
| Update after decrypting on the PC | 9,855,936 | varies, see the note below |
| IE123_EN_base.xdelta | 950,992,240 | 768be955cbfc6ce88712c0820c6a86740b0c71fb2318d84291dd29d70112fcd5 |
| IE123_EN_base_jpvoices.xdelta | 728,314,517 | d5be203f0390ca5b9f6a4dbbac00045867bcb6b85866e2c0b72275841c6c1219 |
| IE123_EN_update.xdelta | 4,855,796 | dd32b85aae33d29ec5c88e2bef04a16f4232d6f47930aa72fd7ab2963a0bf187 |
| IE123_EN_update_jpvoices.xdelta | 4,855,802 | 29c8d48e37933bb1bb7258a6b9a573a237019507f346c9c067c4877584449cc9 |
| Patched base, English voices (.cci) | 2,643,177,472 | 43a3857e96d849301b88a1ec0b9cb7b9086f27bcd02070d77a9cb44b9b9b8b89 |
| Patched base, Japanese voices (.cci) | 2,631,888,896 | bdcd03414599482f034b2096f8bd768a8e4d36ac8cb13aab0f22d862991d0951 |
| Patched update, English voices (.cia) | 9,864,128 | 9d8149a4e80d0c3845df20168c77cc0448c7f8a8fd41423dfd1ac40463caf4fc |
| Patched update, Japanese voices (.cia) | 9,864,128 | 2088585b9d5e60b9b47eb8453b58938b7c83a3e608f814cba4066f725727aea4 |
| Route 2, English voices, download: IE123_EN_update_v1.5.0.7z | 1,943,607,261 | 29a823f2bd8feefe3807f2d766c93946b97441f2db33920e2a14c5c281dd19ba |
| Route 2, Japanese voices, download: IE123_EN_update_v1.5.0_jpvoices.7z | 1,934,614,511 | d79a3aa63ab8b6ff11918fdcd012a403807edac08158db2841018a2ad35ca6e4 |
| Route 2, English voices: IE123_EN_update_v1.5.0.cia | 2,643,014,592 | 0b99fbdd0dccfc8e26d44824093bdede846299441b7850fd94ac5890dd72fcd9 |
| Route 2, Japanese voices: IE123_EN_update_v1.5.0_jpvoices.cia | 2,631,627,712 | bc055164c3435bdbe2a7a598195a0ebcb152e2bab60a4fe86d17665902864a07 |
| Route 3, real 3DS, English voices: IE123_EN_luma_base.zip | 2,043,204,320 | 2a3238b56b40756aefdabaa20be7285880b906cbfc886e45871caaa142b56483 |
| Route 3, real 3DS, Japanese voices: IE123_EN_luma_base_jpvoices.zip | 1,680,842,913 | b3cf40ff66ac79b7f457141c8545ce608a63d5b07931359c8917cb130148b19e |
| Route 3, Azahar with the update, English voices: IE123_EN_luma_with_update.zip | 2,043,229,122 | a5a70ac7c20ad63333d2d5ac29da24521ce71631244486d59b1dec9d7af45ab5 |
| Route 3, Azahar with the update, Japanese voices: IE123_EN_luma_with_update_jpvoices.zip | 1,680,843,214 | 2e3d623b81eb2f8b117f9839ea81556347539b948208ec7be76ff44ab7a39f75 |

The rows down to the patched update files are for Route 1. The last eight are for Routes 2 and 3.

- The decrypted base file's hash won't match anyone else's, and that's expected. Two decrypts of the same CIA differ in a few bytes near the start of the file, and the patch is built to ignore them. Check the encrypted CIA instead, then let the patch tool do the rest. The output hash is the real check.
- The decrypted update works the same way. Its hash changes every time you decrypt it, even from the same CIA, so check the encrypted update's hash instead. The update patch takes either the encrypted or the decrypted update, and the output hash is the real check.
- The patched `.cci` is bigger than 2 GiB. Azahar opens it fine.

For Route 3, check the unzipped folder too. The big game file is `romfs\archive.fa`, the same in the base and with_update packs:

| Inside the pack | Size (bytes) | SHA-256 |
|---|---:|---|
| English voices, `romfs\archive.fa` | 2,017,693,622 | 4b41b81f38f8315a846d9afd419b25e36fafb10fad64428271f5a2148bf22e93 |
| Japanese voices, `romfs\archive.fa` | 2,019,464,070 | f3485acbf1823ad06f00b1469316919ca5e139c8f4bb58dbb5a64082d694f069 |

Unzipped, the English packs are 1,233 files and the Japanese packs 8 files. In bytes: English base pack 2,442,370,255, English with_update pack 2,442,370,314, Japanese base pack 2,027,937,919, Japanese with_update pack 2,027,937,978.

### Checking a file in Windows PowerShell

To check a file in Windows PowerShell:

```
(Get-Item .\yourfile.cci).Length
Get-FileHash .\yourfile.cci -Algorithm SHA256
```
