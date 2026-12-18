# MANIFEST: Confirmatory study

Every line is `sha256  path  bytes`. The files in `data/` other than its README and script are
added at submission by `data/add_release_data.py`, which appends their lines marked `(added)`.

```
5f42d6367e389e3ba96830f0135357c4e06e57a6162573baac4021e7616d9144  README.md  6184
dea90644aaab2465f24a66e940e793fbc9e621de28eecb15a76abe536fb3680e  data/README.md  1749
886e15e1cd9ed1f81ba11051273034ec481d12bfd19a3b99c6dd38fbfabad0a8  data/add_release_data.py  4343
1294a8517de56729d0f2af0e15a33d1117fa2028fa0ada07536e2ca8721b8eb6  plan/PREREGISTRATION.md  9211
df9d0008ac264ebb437a3844a7163f29503ca64e445341d1ae078f558f0953fa  plan/PREREGISTRATION.pdf  45890
c801d014a7c251383e69d0979a40ccb369821cf5e4a80f5bd2e5023a1fcf0912  plan/REGISTRATION.md  657
5e0ac2cda5d27ece1cd3a5ed64d39bf0189e932006ef416a94c69f684f7400d1  results/RUN-RECORD.md  3720
a3b38acb8b6c31f21393f6e796f41ff964dc15dc3d4e88605b66f63e889c49da  results/check_public.txt  788
b29e43c3c061979a0612f0d4550ae3e14cd8923fc5500a322453b11d29596b88  results/check_runs.txt  1552
ad145a4f9cf845d36bbed2e132e6f60b40150ba32cfe306f856afc90ab693bd4  results/check_structure.txt  532
ff7b770563fd5767d220f4b4a067f7c102541ad7ad665a60d53b8ae3f2972455  results/results.json  10927
fe84c70683b811707a130529ee1678f8969f3ef6b0f552076b2ea86e6e55e4c1  results/results.md  3165
ebde4611e26fd300e7069d95cc6a79cc0e61a5d786d8554787705f86534b9485  results/verifier-check_runs.txt  1393
addf5621919ef54b07d131ee727ee20270cc0ca348ed3d30c6c305ae6d713c32  results/verifier-results.json  10871
02e02f7054374684fa59e7b1f6d727bc89a8ea9bc29e0d47cf768a2cd722fed8  scripts/INSTRUCTIONS.md  9225
c5b2b69f20e4260398fd18bfc8dca3a41c737cf43a6f1529f267889f925c52c6  scripts/analyze.py  10871
420fe51153c5d7aabe971f5d5e7a7ea5a39be9fd71b45aa3d21ba4b286566f6e  scripts/check_public.py  2395
89a28b22973b0245fc21de77f7980efe5bcc51d20b7d445fb5c4fbb9c71e9dca  scripts/check_runs.py  4297
bd95c2d9d794349c398bdcbac8add54dd0f2c76fafeaf1bce89d621af926f118  scripts/check_structure.py  3056
3106feff7b7f9fb405cf20ae13f28904b83089bf48c36b8ad34f9edb7dba1021  scripts/mint_holdout_v2.py  5310
7f0d99655dd3d84e70c05ff6ba0c82a2ffa62c6978cc0410e6aa091c7b85e685  scripts/run_all.sh  1788
dfadfab7e1c51b20fd30ae831893847b8b7d30b3810e298d11f42bc750fe21c0  scripts/run_local.py  4694
874f67ee867f63e289aad55d71956a94af46ef1fb9b3659603654529725b5f83  scripts/show_row.py  1358
715a03641814c936e4c67eb0345572fde02fcbef088c6663933ff394bee6aeb7  scripts/split_v2.py  1784
6903737e781f5750c71aab9ca6c9923f3e03677f87bcea39e8cf7c03b2469d4f  data/v2a.jsonl  803876  (added)
cc9a755f7644e7d8ae24fd3d464509657a6862fcdd8c1d3360e56c3af4568d1a  data/runs/result_0_5B_v2a.json  2258  (added)
cc9825e800d07db6b53be55f30a5c4e2eaba8446e8d7a23cd57559d1c8712b18  data/runs/per_item_0_5B_v2a.jsonl  194101  (added)
358ba75e955a0b1a9cdd534bc6cc453644977eb4e37d2358ed09322755f25477  data/runs/transcripts_0_5B_v2a.jsonl  413051  (added)
934029d522cac1f8ac5487cf5bd1c28e0fb5b143b1fb2a1a2f1541d352fb1935  data/logs/0.5B_v2a.log  50548  (added)
d31dc04b4e304c93f6fe66779319006cb03a71cf5e6226d2ed6bfd0915a919d6  data/runs/result_1_5B_v2a.json  2290  (added)
9cd01028a2b948c4fe78dd00f0f2b6e10b2da9caafda2f593622420d7260028f  data/runs/per_item_1_5B_v2a.jsonl  193421  (added)
a329005a34f174d6ec72874659acebe41b8d4f5aefb199f4635bc4eebda8eb8a  data/runs/transcripts_1_5B_v2a.jsonl  176956  (added)
e7f6171b098a476ed1512f03a9b8623a60152773ef7b7925813afe1cb37c61dd  data/logs/1.5B_v2a.log  38702  (added)
913a342c3ea9b283503c2e1cbac5050977f917e7b1304d48722ffc6d411f68e3  data/runs/result_3B_v2a.json  2288  (added)
361e29cce1e358199396c979d1ada37df01f6692de23ba9883162ddc0ff68ffe  data/runs/per_item_3B_v2a.jsonl  193424  (added)
2cdff2e3952393b830c7b5adb3bf57b376d36cf851f40a3a0bfc247560ff3a5c  data/runs/transcripts_3B_v2a.jsonl  177721  (added)
60f9ceac96022160e2dfd8c2b54fb20774eaa4d88f5eebee7d173b4bf5d57b3e  data/logs/3B_v2a.log  39806  (added)
c01b4b4b8d3bd0e0c0347111ae64832053d81ac3a365c8d571c7d5293d0f424c  data/runs/result_7B_v2a.json  2295  (added)
5a61e92aaea6297661d839d9efd900c1ab201038334879c5e25994d37c351651  data/runs/per_item_7B_v2a.jsonl  193427  (added)
93b033e2303da19e7c329242a451c6b61fac323249bc4daf7336f650daedac09  data/runs/transcripts_7B_v2a.jsonl  178201  (added)
5fc3b583eaa5f3a7081439acf653b1d008b7e3c48e0451ca1b68fe8c3b0407a6  data/logs/7B_v2a.log  41029  (added)
4d979b016243cbd58e58d9b431b491b036bac16f4db3cdb0a32e36bb5feef44a  data/runs/result_14B_v2a.json  2291  (added)
3cc192c1b8e214127afd5838fe708bcbbb2d4f14c3834c83ffce3b2607f254b3  data/runs/per_item_14B_v2a.jsonl  192777  (added)
4d5f644b6d98edbe10b07d428a82d55b386984c0c73c750c57f612fb2308ae42  data/runs/transcripts_14B_v2a.jsonl  169178  (added)
00cdb192e40d9578a769ad9a2a58c77fe714fe96443a63a3fb75d188ec4bcf9e  data/logs/14B_v2a.log  46723  (added)
8e30d52bc6b990df1d36a20f79e9184d25f0c4e9ea84bef677584a81ba9f6e31  data/runs/result_7B-R_v2a.json  2312  (added)
dc55573ef26492d580bc045bc5146f69ed6bc0b6f2b9795e6a2c01ac5a2d45e1  data/runs/per_item_7B-R_v2a.jsonl  194863  (added)
3540dc751de997f77bd2d681077fbcb43eb77774b1ad7e032d56fee069bd77d7  data/runs/transcripts_7B-R_v2a.jsonl  3517427  (added)
bf32c721ab72158899fb547699b55de8e466bf90d82cb439c8736e91519083ba  data/logs/7B-R_v2a.log  144422  (added)
3c91f81d7683ded8ea091eaccbfb1b7d49e10e9c630c894b50330bddb4ee28f8  data/runs/result_14B-R_v2a.json  2289  (added)
51f8c9f7b6a46c5631ab7ef1fcc6f8344d70b64617331a230ba31651a5cd27d5  data/runs/per_item_14B-R_v2a.jsonl  194738  (added)
151415eedbe7f2c4435164abe16a2b574def32b6e62b99113d5eb07b1c8d62f3  data/runs/transcripts_14B-R_v2a.jsonl  2872998  (added)
789007112fb186f58d63f3a7a29ee8ea3d961a7bfa715a6e9a950055d9a11bf5  data/logs/14B-R_v2a.log  150229  (added)
9c5907e36a2f9bcbabf5d6f880958f8511c512c2dc7eaa0e8ec4eee702903225  data/runs/result_14B-CoT_v2a.json  2294  (added)
23edf813f10ac6f91efde9d271c2365319d569709f2fd7137bcb7664a9eb6cb8  data/runs/per_item_14B-CoT_v2a.jsonl  194726  (added)
88f5c9cf3ff63addb5a6c162f7671987219c07c1c3c2fb4ef68c54e936c6965b  data/runs/transcripts_14B-CoT_v2a.jsonl  1865489  (added)
cc9d5ab66e9bbe438fc6108d3a45c35a95b4605a2b11c7e051e0ff3130025d67  data/logs/14B-CoT_v2a.log  144071  (added)
3191bf56da3380350a1eb3c9ec3542af3a06c56a65ebb7851b15de407ada2a9a  data/runs/result_7B-CoT_v2a.json  2296  (added)
fa5937a051014cbaeffe3c76c3a1d8ae2e2abb929544bed3e18d6aa6e49f5969  data/runs/per_item_7B-CoT_v2a.jsonl  194818  (added)
7d292d6ee5d84c6cb07feb35d4ee4f5f8f569eaf8dae757d7ab3ffe9c82c1f08  data/runs/transcripts_7B-CoT_v2a.jsonl  3879770  (added)
5e893b2db4099964884bd6fb49cca002f89f98df38acbb38eceb4691cea8851c  data/logs/7B-CoT_v2a.log  140585  (added)
4673c6879d5d7e42d037be572c4615bc2e1b9c78877463c7399108be5150a4a1  data/runs/result_3B-CoT_v2a.json  2311  (added)
4aa96f6482b546fead84731fb8d9f3f69ed1d69431c82a04e2fe8dadcc9c3479  data/runs/per_item_3B-CoT_v2a.jsonl  194711  (added)
44d8f743aceb7af5bbccf1a8e6af7abb7bef1a5d9c168d3b496f3bd2828cc345  data/runs/transcripts_3B-CoT_v2a.jsonl  4150120  (added)
81175e41789b706932ca322634876c021ef21cfdc28a91a1544a36d073848765  data/logs/3B-CoT_v2a.log  129733  (added)
29f7339ac5665a0cae22ef51e28810af1546d94010fe517e2fa6ed07998ce50e  data/runs/result_0_5B-CoT_v2a.json  2258  (added)
4673d99ef43cc5f67a254fab82acbd041bba374b71e210ccee02ab7921d5f23c  data/runs/per_item_0_5B-CoT_v2a.jsonl  193718  (added)
cedffee03b7098f140c19f3a724c791481385f64306189fab9d76cab8658ad77  data/runs/transcripts_0_5B-CoT_v2a.jsonl  285517  (added)
a186338138450aae7c552f5803cae2d1f7447c13b93509f1bf8fb1194e1a145b  data/logs/0.5B-CoT_v2a.log  45418  (added)
c118e1d01dbdc32aacc8e7255b5c9d232143c938d04484c04b4b6ebbb36689ce  scripts/count_long_replies.py  5736  (added)
```
