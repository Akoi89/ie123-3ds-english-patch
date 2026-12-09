# Sizes and hashes

Sizes are in bytes, for tester build 4. Back to the [front page](README.md) or the [install guide](INSTALL.md).

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| Base game, encrypted CIA (v2.5.0), the dump to start from | 1,914,782,720 | abbc2603f7c1cabb07a33adcaf6d77aca214a403822ec2a6745c94cfe8494da2 |
| Base game after decrypting on the PC | 1,914,769,408 | varies, see the note below |
| Update, encrypted CIA (v1.4.0), the dump to start from | 9,855,936 | 21088b326ca4971d5b534114a463c332bb5cef758b7c3749d8cf004cd1f93c19 |
| Update after decrypting on the PC | 9,855,936 | varies, see the note below |
| IE123_EN_base.xdelta | 950,852,844 | d46b1cb35fd9d213fef694f65d59faf5be2b782e605a8e24ae4831f05b28134a |
| IE123_EN_base_jpvoices.xdelta | 728,176,484 | a16a43e6406a086a460bd2f7a4073e1c19a3b04ae56d445aedaa1ea52a95cae7 |
| IE123_EN_update.xdelta | 4,857,361 | 266cd8fa4b5a89773b10b76498d3ed994ec71b4f0ac71a4c5ac21e0b448f490d |
| IE123_EN_update_jpvoices.xdelta | 4,857,343 | 2670fbd2505e25569cf64ea0dafe11774ac5c3299b2b57668344c361571ec2cc |
| Patched base, English voices (.cci) | 2,643,181,568 | 2b8c69fb1807dddeef024a5e8409ab8ad4acda3c69b1107bbf1cf224638fdb3a |
| Patched base, Japanese voices (.cci) | 2,631,892,992 | e81954475237db7f5d8fb250b04a93f484f81e6de0f806c3c557f3b7fd07cf84 |
| Patched update, English voices (.cia) | 9,868,224 | ab6b709255f42fdeb20464abe5136a59794511af9f7c846618eb19e456747e4a |
| Patched update, Japanese voices (.cia) | 9,868,224 | 804fe1ccddf54a45d61ed00a6fc3a7c859b74a3febe4f4b7b89ff3d98ed1db48 |
| Route 2, English voices, download: IE123_EN_update_v1.5.0.7z | 1,943,531,121 | b5c241af13aea894083bb2d1267a98cc1cc57445e04f57dcfbe3d99b47a6fd88 |
| Route 2, Japanese voices, download: IE123_EN_update_v1.5.0_jpvoices.7z | 1,934,510,679 | faa093554b7c82c1d557331820222ad8178a39e010bfa2994528c3b8b840a259 |
| Route 2, English voices: IE123_EN_update_v1.5.0.cia | 2,643,018,688 | c09acd6dcbe53d0c3b2807cbf34194a4a8c8517fa71d38e8cfe9bff8fee3f60e |
| Route 2, Japanese voices: IE123_EN_update_v1.5.0_jpvoices.cia | 2,631,631,808 | 0d422b75471670c87695865c346faed90f420ff06f5985e3b25a7b015d090cc5 |
| Route 3, real 3DS, English voices: IE123_EN_luma_base.zip | 2,042,852,383 | d57ca816b0503b74537a66dbb7ccbec2eb3b45354568296cd621f9f202108bad |
| Route 3, real 3DS, Japanese voices: IE123_EN_luma_base_jpvoices.zip | 1,680,513,546 | 7d53b56c69716caa17881864596e3721fb417df557f4048c8928eef1cb3c2fc6 |
| Route 3, Azahar with the update, English voices: IE123_EN_luma_with_update.zip | 2,042,877,251 | 036906697b044ef8899da98305cce0f623fdf39b3acb93bee8da8d6181dc3866 |
| Route 3, Azahar with the update, Japanese voices: IE123_EN_luma_with_update_jpvoices.zip | 1,680,513,911 | 6e3243e70ff4ad14892c81eacc75529dfe921446c50c9036c61c39f772233256 |

The rows down to the patched update files are for Route 1. The last eight are for Routes 2 and 3.

- The decrypted base file's hash won't match anyone else's, and that's expected. Two decrypts of the same CIA differ in a few bytes near the start of the file, and the patch is built to ignore them. Check the encrypted CIA instead, then let the patch tool do the rest. The output hash is the real check.
- The decrypted update works the same way. Its hash changes every time you decrypt it, even from the same CIA, so check the encrypted update's hash instead. The update patch takes either the encrypted or the decrypted update, and the output hash is the real check.
- The patched `.cci` is bigger than 2 GiB. Azahar opens it fine.

For Route 3, check the unzipped folder too. The big game file is `romfs\archive.fa`, the same in the base and with_update packs:

| Inside the pack | Size (bytes) | SHA-256 |
|---|---:|---|
| English voices, `romfs\archive.fa` | 2,017,693,622 | b5d12eb64c40de0eb2c9bf3513d83c0141717468bda69d2067dfe5e8ed5e4888 |
| Japanese voices, `romfs\archive.fa` | 2,019,464,070 | 2258f979ea9373230325b0b4a7ab779a3e192fa4be7b476b1905bfe12f92afe5 |

Unzipped, the English packs are 1,233 files and the Japanese packs 8 files. In bytes: English base pack 2,442,374,351, English with_update pack 2,442,374,410, Japanese base pack 2,027,942,015, Japanese with_update pack 2,027,942,074.

### Checking a file in Windows PowerShell

To check a file in Windows PowerShell:

```
(Get-Item .\yourfile.cci).Length
Get-FileHash .\yourfile.cci -Algorithm SHA256
```
