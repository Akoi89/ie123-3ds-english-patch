# Sizes and hashes

Sizes are in bytes, for version 5. Back to the [front page](README.md) or the [install guide](INSTALL.md).

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| Base game, encrypted CIA (v2.5.0), the dump to start from | 1,914,782,720 | abbc2603f7c1cabb07a33adcaf6d77aca214a403822ec2a6745c94cfe8494da2 |
| Base game after decrypting on the PC | 1,914,769,408 | varies, see the note below |
| Update, encrypted CIA (v1.4.0), the dump to start from | 9,855,936 | 21088b326ca4971d5b534114a463c332bb5cef758b7c3749d8cf004cd1f93c19 |
| Update after decrypting on the PC | 9,855,936 | varies, see the note below |
| IE123_EN_base.xdelta | 951,240,908 | 977b2d779e499a77722847712d55c061c2ae382e7c432d71d2f73c8c5e4884e6 |
| IE123_EN_base_jpvoices.xdelta | 728,624,903 | 27e5e933246c2b789ea611a92ba3d7fcb3638d57eaa6ad5492e718a5f3cf62e6 |
| IE123_EN_update.xdelta | 4,861,675 | 0857a871361526b10b950908c9b29ce4c2c59272808e61b4eaf1aab983f779f1 |
| IE123_EN_update_jpvoices.xdelta | 4,861,698 | 9e8c5dc571c996dd92378015b1457d042ddf1a56c40a806ae6fae2631b0d8875 |
| Patched base, English voices (.cci) | 2,643,271,680 | 98e2008d050dece851991bc6f27954558c0e65ed41d8645e61a59847e8a668fd |
| Patched base, Japanese voices (.cci) | 2,631,983,104 | 47017e641723772f9d85036a6e3e79741d9323b92c6f83a5588803b7ed56c7b3 |
| Patched update, English voices (.cia) | 9,868,224 | 2c9eb2219b6de4f4aad92814141ffa88d9da974daa13f2b9c809d4ddede453ff |
| Patched update, Japanese voices (.cia) | 9,868,224 | 9bbb9c7445db147305d117202472e81c956874a874b9aee155b6cbf0ef5f151c |
| Route 2, English voices, download: IE123_EN_update_v1.5.0.7z | 1,943,576,908 | 71d4ceed83730d2a7b606adaced7317dfdfab46f6b28a5ce3f6e0a614c758d88 |
| Route 2, Japanese voices, download: IE123_EN_update_v1.5.0_jpvoices.7z | 1,934,627,604 | 22fc3f2405f0fbe75e4cabe0b32399d3b0236548dc875f03efb771fff8cac260 |
| Route 2, English voices: IE123_EN_update_v1.5.0.cia | 2,643,104,704 | c9507b7cd91e6a72cbec20874be7a2bed9468f144ba902e487d6118348f5b930 |
| Route 2, Japanese voices: IE123_EN_update_v1.5.0_jpvoices.cia | 2,631,717,824 | c0b235163e84d14a3d34dcc43994602cf5af5fcce3381598fe17b241cf3ddf38 |
| Route 3, real 3DS, English voices: IE123_EN_luma_base.zip | 2,042,872,184 | a4b8a5f50546a0f4b8e96e04423ffc75de11c77cd45cf6e6b7c46b593ba65974 |
| Route 3, real 3DS, Japanese voices: IE123_EN_luma_base_jpvoices.zip | 1,680,532,744 | f8a7e9dacfff9b09ae7123d01399830cb421101bc3c90423f4f463f44cd895f8 |
| Route 3, Azahar with the update, English voices: IE123_EN_luma_with_update.zip | 2,042,872,665 | daa7155bde2681748855e724fdb58f2d31225e225778afb5f2a6a34f3f4ce35e |
| Route 3, Azahar with the update, Japanese voices: IE123_EN_luma_with_update_jpvoices.zip | 1,680,533,224 | 0208af28498301f5869491ad834a7bea3063bdaf8efdf6c6f8d9d9bf5c3e1652 |

The rows down to the patched update files are for Route 1. The last eight are for Routes 2 and 3.

- The decrypted base file's hash won't match anyone else's, and that's expected. Two decrypts of the same CIA differ in a few bytes near the start of the file, and the patch is built to ignore them. Check the encrypted CIA instead, then let the patch tool do the rest. The output hash is the real check.
- The decrypted update works the same way. Its hash changes every time you decrypt it, even from the same CIA, so check the encrypted update's hash instead. The update patch takes either the encrypted or the decrypted update, and the output hash is the real check.
- The patched `.cci` is bigger than 2 GiB. Azahar opens it fine.

For Route 3, check the unzipped folder too. The big game file is `romfs\archive.fa`, the same in the base and with_update packs:


| Inside the pack | Size (bytes) | SHA-256 |
|---|---:|---|
| English voices, `romfs\archive.fa` | 2,017,780,078 | c74bcb1e3f041d65737df57a53b4f54b431af22074902eb5d9fa993cc2e024a5 |
| Japanese voices, `romfs\archive.fa` | 2,019,550,526 | 64ea306093561cf40b4c51d761bd3f677293e59e669c5c973a0e7ce99655399c |

Unzipped, the English packs are 1233 files and the Japanese packs 8 files. In bytes: English base pack 2,442,511,450, English with_update pack 2,442,511,450, Japanese base pack 2,028,079,114, Japanese with_update pack 2,028,079,114.

### Checking a file in Windows PowerShell

To check a file in Windows PowerShell:

```
(Get-Item .\yourfile.cci).Length
Get-FileHash .\yourfile.cci -Algorithm SHA256
```
