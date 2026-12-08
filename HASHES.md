# Sizes and hashes

Sizes are in bytes, for tester build 3. Back to the [front page](README.md) or the [install guide](INSTALL.md).

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| Base game, encrypted CIA (v2.5.0), the dump to start from | 1,914,782,720 | abbc2603f7c1cabb07a33adcaf6d77aca214a403822ec2a6745c94cfe8494da2 |
| Base game after decrypting on the PC | 1,914,769,408 | varies, see the note below |
| Update, encrypted CIA (v1.4.0), the dump to start from | 9,855,936 | 21088b326ca4971d5b534114a463c332bb5cef758b7c3749d8cf004cd1f93c19 |
| Update after decrypting on the PC | 9,855,936 | varies, see the note below |
| IE123_EN_base.xdelta | 950,975,433 | b931baf58bc751320fd8eccf31865dc7eded8141d33fdf63e0429690d4a1cee2 |
| IE123_EN_base_jpvoices.xdelta | 728,208,375 | 0386fbdc3ac21b065aa6d1ea412daad8f2e997d0ab210456d31f81d64132456a |
| IE123_EN_update.xdelta | 4,855,788 | 08e757585e4859fc2cdc170d587ae9f1342f041c2afbddccebd2a27c06930d26 |
| IE123_EN_update_jpvoices.xdelta | 4,855,823 | 3b736e8d239d5ed0ed8cae2466a4ce14679125e10483a516934cb72d8016e21d |
| Patched base, English voices (.cci) | 2,643,054,592 | 80783fd2653df4ff1bdb9a429593eed733375c5a63a85b646044c5009f8f85f2 |
| Patched base, Japanese voices (.cci) | 2,631,766,016 | 14b38fda3e6b133a20fc9330d3bed55883142958d30edc1e37b5b815e803d67f |
| Patched update, English voices (.cia) | 9,864,128 | aee5715ffc7919d9f2754c14a64e10ea2e436c99e6ba29397cebe365177fb118 |
| Patched update, Japanese voices (.cia) | 9,864,128 | ac099a7287be1b0adb86db5b837f0706ea5ff6c61317778af276e30396237054 |
| Route 2, English voices, download: IE123_EN_update_v1.5.0.7z | 1,943,506,530 | 2f1ea461dae086b9c2f3e5bf448ac03b18d4e4a2f8bed454f2d0dfcc27c08002 |
| Route 2, Japanese voices, download: IE123_EN_update_v1.5.0_jpvoices.7z | 1,934,421,190 | 7631418033a1dc8be0e5286c90023105e7aef283803015d2e811f1fb5c8b960f |
| Route 2, English voices: IE123_EN_update_v1.5.0.cia | 2,642,891,712 | f087651396f32cdf601fe4d26a630f06bb0537fd1463bc647c160ff5e5ca2edf |
| Route 2, Japanese voices: IE123_EN_update_v1.5.0_jpvoices.cia | 2,631,504,832 | 660361c0bd4bfc6680a7501cff606738ce9f56de3c5412f2514bbccd70e6ef02 |
| Route 3, real 3DS, English voices: IE123_EN_luma_base.zip | 2,043,094,507 | a7bb6c73d41d5594c61170a059500c8675932dce0b37acab3f046b89f8c606f5 |
| Route 3, real 3DS, Japanese voices: IE123_EN_luma_base_jpvoices.zip | 1,680,728,128 | 71fe5da0b38afc5de81ba93d258db49c0e70a818906e7bc2719198577e120dee |
| Route 3, Azahar with the update, English voices: IE123_EN_luma_with_update.zip | 2,043,119,292 | e2ac9fa7cfd575d049345c0c1129bee75dfd0b20d9c5bc3508edcf5bbd384708 |
| Route 3, Azahar with the update, Japanese voices: IE123_EN_luma_with_update_jpvoices.zip | 1,680,728,412 | f326485b1dcaa403aba0ed688e38017e85e1a2f05e399f75492153fa4bc1009f |

The rows down to the patched update files are for Route 1. The last eight are for Routes 2 and 3.

- The decrypted base file's hash won't match anyone else's, and that's expected. Two decrypts of the same CIA differ in a few bytes near the start of the file, and the patch is built to ignore them. Check the encrypted CIA instead, then let the patch tool do the rest. The output hash is the real check.
- The decrypted update works the same way. Its hash changes every time you decrypt it, even from the same CIA, so check the encrypted update's hash instead. The update patch takes either the encrypted or the decrypted update, and the output hash is the real check.
- The patched `.cci` is bigger than 2 GiB. Azahar opens it fine.

For Route 3, check the unzipped folder too. The big game file is `romfs\archive.fa`, the same in the base and with_update packs:

| Inside the pack | Size (bytes) | SHA-256 |
|---|---:|---|
| English voices, `romfs\archive.fa` | 2,017,571,696 | 8d5d8f55668312c5018d6845315291f751e02fd94c8336477ed5b38ac4188c92 |
| Japanese voices, `romfs\archive.fa` | 2,019,342,144 | c6ad51fa055a4598b60a58a76cc78e51eb257fa65b152c963f6bef5855939491 |

Unzipped, the English packs are 1,233 files and the Japanese packs 8 files. In bytes: English base pack 2,442,248,329, English with_update pack 2,442,248,388, Japanese base pack 2,027,815,993, Japanese with_update pack 2,027,816,052.

### Checking a file in Windows PowerShell

To check a file in Windows PowerShell:

```
(Get-Item .\yourfile.cci).Length
Get-FileHash .\yourfile.cci -Algorithm SHA256
```
