# Sizes and hashes

Sizes are in bytes, for version 5. Back to the [front page](README.md) or the [install guide](INSTALL.md).

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| Base game, encrypted CIA (v2.5.0), the dump to start from | 1,914,782,720 | abbc2603f7c1cabb07a33adcaf6d77aca214a403822ec2a6745c94cfe8494da2 |
| Base game after decrypting on the PC | 1,914,769,408 | varies, see the note below |
| Update, encrypted CIA (v1.4.0), the dump to start from | 9,855,936 | 21088b326ca4971d5b534114a463c332bb5cef758b7c3749d8cf004cd1f93c19 |
| Update after decrypting on the PC | 9,855,936 | varies, see the note below |
| IE123_EN_base.xdelta | 951,238,846 | f97cc2035276194e7ffdafbd4f26cedb697059b6ebeea3e3c2dee0a18bb7af08 |
| IE123_EN_base_jpvoices.xdelta | 728,863,693 | 9ccb4f7724157170f72c8c42b9fbb8c4e55dbb98d0dbce66511c52247858350e |
| IE123_EN_update.xdelta | 4,861,676 | e3acf8d25e8de61d1da714fce3f48398befeaa616ac2aaea26a6925feaaca29b |
| IE123_EN_update_jpvoices.xdelta | 4,861,693 | 150a496d1fed190e1cd876967516ef03b64cb9f6306df645c06ca15246032d5a |
| Patched base, English voices (.cci) | 2,643,271,680 | 2ef5a99b206687f2438a84db9a21506c469add0ac0d203d773d8f7c1122c7b63 |
| Patched base, Japanese voices (.cci) | 2,673,254,400 | 86fb605e48df65f0d43a0d4d4fbdb3dd5a094cb2ee2ffc8ab6c105bd09573ad5 |
| Patched update, English voices (.cia) | 9,868,224 | 5874fa19235769c6288b4e60faf322b50d5e0b29b5dceb03084d2b89e5938145 |
| Patched update, Japanese voices (.cia) | 9,868,224 | d782afac4f8e31d4ac533e09ce37f06cbdcd3f38c6c969617869e723762ae83b |
| Route 2, English voices, download: IE123_EN_update_v1.5.0.7z | 1,943,558,792 | b6a6d227f4cd31815e3e5c4e0bf7a7a1fdc57594553a4483bb7ebc3e14441816 |
| Route 2, Japanese voices, download: IE123_EN_update_v1.5.0_jpvoices.7z | 1,961,438,940 | 63ce1ecb2daa0a9a0f2baa8fe405a75806e87d911fbefac8fe7a35e1add767f2 |
| Route 2, English voices: IE123_EN_update_v1.5.0.cia | 2,643,104,704 | e1dcaa58af68cc6c9e2b4ed4395da80f7bcb4c37bca38489424e47d0205caa9f |
| Route 2, Japanese voices: IE123_EN_update_v1.5.0_jpvoices.cia | 2,672,985,024 | c320db899118ebf9e74dc79facc2742f88f5c9c39362dd54cc5bd85bc63fa148 |
| Route 3, real 3DS, English voices: IE123_EN_luma_base.zip | 2,042,856,191 | 306f71026c17df20f90a78a1f37106c86fd1ec3e945084d4f1db9fb70e78ed98 |
| Route 3, real 3DS, Japanese voices: IE123_EN_luma_base_jpvoices.zip | 1,680,872,851 | afdb037414fa96e48ee846bd7388aea36206990780688d03582e23816c4fd34f |
| Route 3, Azahar with the update, English voices: IE123_EN_luma_with_update.zip | 2,042,856,669 | 1fd95b01d98384937c41ca7d2158c7d1fe21cbf353ca6283fea2d590c9e4e985 |
| Route 3, Azahar with the update, Japanese voices: IE123_EN_luma_with_update_jpvoices.zip | 1,680,873,328 | 07c460ef31979eb1e3ee219c30d7e84c2cebba612ea39a85ddd0e98dacc3eb0c |
| Route 1 for romhacking.net, English voices: IE123_EN_RHDN_v5.zip | 956,107,986 | 717d99b2157f3abb34c5a03d7335274d9134dee564f4abb2a31b4c5ff2048c7e |
| Its readme on its own: IE123_EN_README_v5.txt | 17,423 | df5939f06d3c2f2d1742618aae9e5c5cd2678da02dbc474bb35861983af35580 |

The rows down to the patched update files are for Route 1. The last eight are for Routes 2 and 3.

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
