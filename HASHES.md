# Sizes and hashes

Sizes are in bytes. Back to the [front page](README.md) or the [install guide](INSTALL.md).

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| Base game, encrypted CIA (v2.5.0), the dump to start from | 1,914,782,720 | abbc2603f7c1cabb07a33adcaf6d77aca214a403822ec2a6745c94cfe8494da2 |
| Base game after decrypting on the PC | 1,914,769,408 | varies, see the note below |
| Update, encrypted CIA (v1.4.0), the dump to start from | 9,855,936 | 21088b326ca4971d5b534114a463c332bb5cef758b7c3749d8cf004cd1f93c19 |
| Update after decrypting on the PC | 9,855,936 | varies, see the note below |
| IE123_EN_base.xdelta | 950,012,998 | 63ba4f2db30296f529e7b450b5b128879914552801df5dbb4f0991671f1900a6 |
| IE123_EN_base_jpvoices.xdelta | 727,437,406 | 57430c840fff6b8d7a3b0b071fa8c3c268848eb3f62ebbd5df837d317777133e |
| IE123_EN_update.xdelta | 4,854,225 | f3872bdec0bb0d9eb1b4d17a31957373883de1f82bebc391ae2cb8f3e18f6cfc |
| IE123_EN_update_jpvoices.xdelta | 4,854,283 | 2c0987b69e1282c73501209a0138ee07024bdaf2b0fc9e87f496318f6a60d4cc |
| Patched base, English voices (.cci) | 2,636,898,304 | 9dc6946b54c1dca0242d3ab62a047f9f090844ff2cb2164e523d3ef9ed2cc92c |
| Patched base, Japanese voices (.cci) | 2,625,609,728 | 64699123f0fe74508a5972b89882a781be9cdc5a9478a0120f6ccb93921a4e3e |
| Patched update, English voices (.cia) | 9,855,936 | 4dd59cfbf22bc246127bfef40b59636c029afaefa20af9887d62799d6b053ee4 |
| Patched update, Japanese voices (.cia) | 9,855,936 | e767045643f59350558a1a1a117bf77f084441b9faab84dfbb010a8470b3a7d4 |
| Route 2, English voices, download: IE123_EN_update_v1.5.0.7z | 1,942,143,943 | 44ab74488ddad63fc9be307752257c1434df6889733aa298fcbdc6269964637e |
| Route 2, Japanese voices, download: IE123_EN_update_v1.5.0_jpvoices.7z | 1,936,948,212 | 10e603107fe7d29a99eaf75ade224870d30645e12de58203794e2ed81f4a978d |
| Route 2, English voices: IE123_EN_update_v1.5.0.cia | 2,636,731,328 | 43ab4c2e24b423f990b28032f245956f9c5bdeb28b4f9a13de4160cb24dbe99a |
| Route 2, Japanese voices: IE123_EN_update_v1.5.0_jpvoices.cia | 2,625,348,544 | 041895e6f19b2fdf7b5c371b024a9e2a0c6369d013c185bbfe7360a4e864bd82 |
| Route 3, English voices, no update: IE123_EN_luma_base.zip | 2,041,874,936 | 81a3781e2b9bfd8fa2b8dcc6d05e984a7ed5120328567d841eb78ea5d0cc2452 |
| Route 3, English voices, update installed: IE123_EN_luma_with_update.zip | 2,041,875,034 | 35b633c1b9563bcb1b739dd111a9e2ba286849d217ea386fdc8d1bdbff74e3b6 |
| Route 3, Japanese voices, no update: IE123_EN_luma_base_jpvoices.zip | 1,679,505,176 | 04e9fdddfda0a361d77022aac655fdaa20592f33c4d548edcfcc36c98712f421 |
| Route 3, Japanese voices, update installed: IE123_EN_luma_with_update_jpvoices.zip | 1,679,505,277 | 1cced2bb5a7316d41559de5e830488766873ef8c1b7f4e090a58c5ee46a37296 |

The rows down to the patched update files are for Route 1. The last eight are for Routes 2 and 3.

- The decrypted base file's hash won't match anyone else's, and that's expected. Two decrypts of the same CIA differ in a few bytes near the start of the file, and the patch is built to ignore them. Check the encrypted CIA instead, then let the patch tool do the rest. The output hash is the real check.
- The decrypted update works the same way. Its hash changes every time you decrypt it, even from the same CIA, so check the encrypted update's hash instead. The update patch takes either the encrypted or the decrypted update, and the output hash is the real check.
- The patched `.cci` is bigger than 2 GiB. Azahar opens it fine.

For Route 3, check the unzipped folder too. The big game file `romfs\archive.fa` is the same in both English packs and the same in both Japanese packs:

| Inside the pack | Size (bytes) | SHA-256 |
|---|---:|---|
| English voices, `romfs\archive.fa` | 2,011,472,248 | b1b7b061e2e8268fab50e4a4b1fd404a3e9b44ef28ab6ceb0789ff17b57eaf90 |
| Japanese voices, `romfs\archive.fa` | 2,013,242,696 | f2547a29e7800da37c39efd52f840b05c94b3d66158651d6307610d0328fc53b |

Each unzipped English pack is 1,233 files and 2,436,140,748 bytes. Each unzipped Japanese pack is 8 files and 2,021,708,412 bytes. The "no update" and "update" versions of a pack differ in `code.ips` and four `.cro` files and the `static.crr` file, which is why you can't swap them.

### Checking a file in Windows PowerShell

To check a file in Windows PowerShell:

```
(Get-Item .\yourfile.cci).Length
Get-FileHash .\yourfile.cci -Algorithm SHA256
```
