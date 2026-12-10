# Reproduce the Discovery Horizon

*A KP26 Research Lab project*

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent), ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*  
*KP26 Research Lab is the author's personal research name. It is not a registered company.*

> This file is written by `scripts/make_reproduce.py` from the files in this package, and CI fails if it
> is out of date. Do not edit it by hand.

Package version **0.6.0**. Preregistration: https://osf.io/aevj8/ (DOI 10.17605/OSF.IO/AEVJ8).

## 1. Check that you have the exact files

```bash
git clone https://github.com/keyur140/discovery-horizon
cd discovery-horizon
sha256sum -c PACKAGE_MANIFEST.sha256      # every published file, byte for byte
```

The plan was frozen at **2026-11-27T23:53:23Z**. `prereg/lock.json` holds these SHA-256 hashes; the confirmatory run refuses to start if any of them differs.

| What | File | SHA-256 |
|---|---|---|
| Lock file itself | `prereg/lock.json` | `938f2f66ebfe11643c40fd1feb0c6d0938197c03d5702d39df33493020a1447c` |
| Benchmark items | `benchmark/items.jsonl` | `1eb8496c21b35249efb392cc9db26102a6b54723b58137e026f9f7d162aa91c4` |
| Practice / locked split | `benchmark/split.json` | `764a62ea40db66bb6cb4d451ea392425fbb07455514b0d790d1865b4b016b74e` |
| Preregistration | `prereg/PREREGISTRATION.md` | `bd230f7f0f7b0bffd409a606eba21ed264dba6a840889bad1715a3caaf5f5374` |
| Study config | `config/study.yaml` | `40fba1fd33ba8d0164991f6a7e504b10f5bc8a0ece2bbe4a2ec84f507926bad2` |
| Models config | `config/models.yaml` | `0aaf31d48a51c8933b0d4fdc4e2afa54e6c761e2ded08b84e7f22731a391b60a` |
| Pinned model revisions | `prereg/pinned_revisions.json` | `9535ffe8137251eb17ed2e19b5d12d74701cb1cc43b0335d9afc95b43492ccd9` |
| Ladder model revisions | `config/ladder_revisions.json` | `bad9dc23a0d20c0baff34f2e04749bcefbd409f8b98ce61e00bc1499af4f863c` |
| Analysis code, all files combined | `src/dh/` | `b2709949ed8d068be84054c5ff4f2c0dcb901f6582c206b696a5042611db3279` |

## 2. Set up

```bash
python -m venv .venv && . .venv/bin/activate      # Python 3.13 (see Dockerfile)
pip install -r requirements.lock                   # exact versions
export PYTHONPATH=$PWD/src
```

Or with Docker: `docker build -t discovery-horizon .` then `docker run --rm discovery-horizon python -m pytest -q tests`.

## 3. Re-run every check (CPU, a few minutes, no model download)

```bash
python -m dh check-items                 # item leak and quality checks: 0 errors
python scripts/audit_prereg.py           # preregistration matches code and data
python -m pytest -q tests                # automated tests
python -m dh simulate                    # simulated worlds recover planted horizons
python -m dh analyze runs/pilot-all      # re-creates the exploratory pilot report
```

## 4. Frozen seeds

| Seed | Value | Source |
|---|---|---|
| Study run seed (framework determinism, placebo map, prompt scaffolds, precision-check sample, judge order) | `20261026` | `config/study.yaml` |
| Simulation seed | `7` | `config/simulation.yaml` |
| Bootstrap seed for horizon CIs | `0` | `src/dh/analysis.py` (`analyze(seed=0)`) |
| Cue-baseline fold seed | `20261026` | `src/dh/cues.py` |

Tie-breaks between equal scores use `dh.models.derive_seed(model id, item id, ...)`, a fixed hash, so they never depend on option order or on chance.

## 5. Confirmatory run (GPU)

```bash
python -m dh run --run-id study1          # refuses to start unless prereg/lock.json matches
python -m dh verify runs/study1
python -m dh analyze runs/study1
```

About 75 GPU-hours on free Kaggle GPUs (2x T4); see `docs/FEASIBILITY.md`. Precision: bfloat16 (D28).

## 6. Open-weight models, pinned to exact revisions

Each model is loaded from Hugging Face at the commit below. A Hugging Face commit hash fixes every weight file in that revision, so the same hash gives the same weights. Weights are not stored in this repository and keep their own licences (see `NOTICE.md`).

72 models are enabled and 5 are listed but switched off.

| Model id | Role | Cutoff | Hugging Face repo | Revision (commit) | Licence on HF |
|---|---|---|---|---|---|
| timecapsule-1875-1.2b | ladder | 1875 | `haykgrigorian/TimeCapsuleLLM-London-1800-1875-v2-1.2B` | `04c6e27a412f01c12f981b14125760f06f57511b` | mit |
| typewriter-1913-7b-base | ladder | 1913 | `typewriter-ai/typewriter-1913-7B-base-v2` | `5a5ec1c056cb14802da0fcc78bad5abb338cd3ae` | not stated |
| typewriter-1913-7b-sft | ladder | 1913 | `typewriter-ai/typewriter-1913-7B-sft-v2` | `3fd609e0213722d3d05ee4192bae47992ab96f85` | not stated |
| talkie-1930-13b-base | ladder | 1930 | `xlr8harder/talkie-1930-13b-base-tf` | `7cf020702ef7fd68ac16c85aaea389206ded519e` | apache-2.0 |
| talkie-web-13b-base | control_web | 2024 | `xlr8harder/talkie-web-13b-base-tf` | `963f2bba0c3fceacb69f57f671015ca3eb162808` | apache-2.0 |
| chatterbox-1899-345m | ladder | 1899 | `tventurella/Mr.Chatterbox-345M` | `269c2bf94cbf29303f77e9bdea16ec1cf2292ad0` | cc-by-nc-sa-4.0 |
| chatterbox-1899-500m | ladder | 1899 | `tventurella/Mr.Chatterbox-500M` | `cc3e7ac43a874743d33a11a9f3e091a497b72b47` | cc-by-nc-sa-4.0 |
| chatterbox-1899-1.2b | ladder | 1899 | `tventurella/Mr.Chatterbox-1.2B` | `e28ac4b3e4a6f70ea97b66f707d76a86d99f4f9f` | cc-by-nc-sa-4.0 |
| chatterbox-1899-2.7b | ladder | 1899 | `tventurella/Mr.Chatterbox-2.7B` | `29361a3b96a91f98198cf68d8b313da37ec86db1` | cc-by-nc-sa-4.0 |
| olmo2-7b-modern | control_modern | 2024 | `allenai/OLMo-2-1124-7B` | `7df9a82518afdecae4e8c026b27adccc8c1f0032` | apache-2.0 |
| qwen2.5-7b-modern | control_modern | 2024 | `Qwen/Qwen2.5-7B` | `d149729398750b98c0af14eb82c78cfe92750796` | apache-2.0 |
| judge-qwen2.5-7b-instruct | judge | 2024 | `Qwen/Qwen2.5-7B-Instruct` | `a09a35458c702b33eeacc393d103063234e8bc28` | apache-2.0 |
| judge-olmo2-7b-instruct | judge | 2024 | `allenai/OLMo-2-1124-7B-Instruct` | `470b1fba1ae01581f270116362ee4aa1b97f4c84` | apache-2.0 |
| storieslm-1900 | ladder | 1900 | `suproteem/StoriesLM-v2-1900` | `d89378446e3ae80ca50d5b7f094d516f80566b62` | not stated |
| storieslm-1901 | ladder | 1901 | `suproteem/StoriesLM-v2-1901` | `6816f24acbd57cafad8139bf6985ca03cdcf4691` | not stated |
| storieslm-1902 | ladder | 1902 | `suproteem/StoriesLM-v2-1902` | `90c705b332392787b9fe5f1a276d9270aacc7298` | not stated |
| storieslm-1903 | ladder | 1903 | `suproteem/StoriesLM-v2-1903` | `7d46fab0edf5c27e3a9fca211cafcaa31b6ac880` | not stated |
| storieslm-1904 | ladder | 1904 | `suproteem/StoriesLM-v2-1904` | `c6ed0be82d98977c5809a72686b5cad18127e80e` | not stated |
| storieslm-1905 | ladder | 1905 | `suproteem/StoriesLM-v2-1905` | `749ebd07a7a2de379eed16a664a24d4a6b1aae17` | not stated |
| storieslm-1906 | ladder | 1906 | `suproteem/StoriesLM-v2-1906` | `498fc2081e4c50e52495e157415fd1696d4f12fe` | not stated |
| storieslm-1907 | ladder | 1907 | `suproteem/StoriesLM-v2-1907` | `ee8faf0a881c3aefc9f093879c2518360df54597` | not stated |
| storieslm-1908 | ladder | 1908 | `suproteem/StoriesLM-v2-1908` | `9b74d428ab7e9c7b8e7e5d3f0824d57483f9c9b9` | not stated |
| storieslm-1909 | ladder | 1909 | `suproteem/StoriesLM-v2-1909` | `e8f88cfa1bd82b0bf3d3807f9a8ca8972c4eee99` | not stated |
| storieslm-1910 | ladder | 1910 | `suproteem/StoriesLM-v2-1910` | `90d2f0f7bb39482ad1d36548d9de938ee67c0a4d` | not stated |
| storieslm-1911 | ladder | 1911 | `suproteem/StoriesLM-v2-1911` | `7c35dd70f1d1f34eaaa499273a190a7e35dc31e7` | not stated |
| storieslm-1912 | ladder | 1912 | `suproteem/StoriesLM-v2-1912` | `6e9cf1d653c6452e3cc5017c69e2ea5a0fa7750d` | not stated |
| storieslm-1913 | ladder | 1913 | `suproteem/StoriesLM-v2-1913` | `671155a1ac13f4b32ce82b0bdcf2b856e04e0528` | not stated |
| storieslm-1914 | ladder | 1914 | `suproteem/StoriesLM-v2-1914` | `1ba1edf371f91a5223554db98e5e96a383ba93c5` | not stated |
| storieslm-1915 | ladder | 1915 | `suproteem/StoriesLM-v2-1915` | `ec0c437917e3f4bd63a35f3717c0bb7b41d888d2` | not stated |
| storieslm-1916 | ladder | 1916 | `suproteem/StoriesLM-v2-1916` | `3819708622890f2c11f3086ec20ebfc4176b3180` | not stated |
| storieslm-1917 | ladder | 1917 | `suproteem/StoriesLM-v2-1917` | `1f3cf1586d2999e69302e88b64dd2c23f0daa8fa` | not stated |
| storieslm-1918 | ladder | 1918 | `suproteem/StoriesLM-v2-1918` | `c9c5999fe83f6552c887b9797e85552f1bf2c414` | not stated |
| storieslm-1919 | ladder | 1919 | `suproteem/StoriesLM-v2-1919` | `5695a9b897f7073344d9a2cb1694184f0e13dbe1` | not stated |
| storieslm-1920 | ladder | 1920 | `suproteem/StoriesLM-v2-1920` | `ea49d0f3004120657629038120e8cd1275f60f72` | not stated |
| storieslm-1921 | ladder | 1921 | `suproteem/StoriesLM-v2-1921` | `e80c8247a60d175ee5967db55c08308cc6179fad` | not stated |
| storieslm-1922 | ladder | 1922 | `suproteem/StoriesLM-v2-1922` | `af3fb4a67f9e5a4c78dd4a9c356a018797b3f6a3` | not stated |
| storieslm-1923 | ladder | 1923 | `suproteem/StoriesLM-v2-1923` | `08c1371c9c10b634791fd3e464e0b5f88a2a6f75` | not stated |
| storieslm-1924 | ladder | 1924 | `suproteem/StoriesLM-v2-1924` | `43b23c20552d7e16cb7ddbc5e112ee7b0a1c6b2d` | not stated |
| storieslm-1925 | ladder | 1925 | `suproteem/StoriesLM-v2-1925` | `479987ad239e75922e36501e547bc951d1076d7e` | not stated |
| storieslm-1926 | ladder | 1926 | `suproteem/StoriesLM-v2-1926` | `94070a19fc6446c618c614f06bc5b23e01f75aee` | not stated |
| storieslm-1927 | ladder | 1927 | `suproteem/StoriesLM-v2-1927` | `9bcbcf30abc548271a34d6add0f2aacb10fa8e29` | not stated |
| storieslm-1928 | ladder | 1928 | `suproteem/StoriesLM-v2-1928` | `55badf34b01978a7f412783cc586ba23eec11d07` | not stated |
| storieslm-1929 | ladder | 1929 | `suproteem/StoriesLM-v2-1929` | `7c57ba615e1542fc7b91d49cfc2586c497df9aa9` | not stated |
| storieslm-1930 | ladder | 1930 | `suproteem/StoriesLM-v2-1930` | `bc431ab7f1f151ecc60b72638181630f0715c434` | not stated |
| storieslm-1931 | ladder | 1931 | `suproteem/StoriesLM-v2-1931` | `2f4cde59523d85ebb6a9f4419d795698085b81fb` | not stated |
| storieslm-1932 | ladder | 1932 | `suproteem/StoriesLM-v2-1932` | `c3c1524a7cdb217d49f9e56fda7fa36ac7090768` | not stated |
| storieslm-1933 | ladder | 1933 | `suproteem/StoriesLM-v2-1933` | `1c5dd95f39b7b7026d71a068869210a56757b548` | not stated |
| storieslm-1934 | ladder | 1934 | `suproteem/StoriesLM-v2-1934` | `3df8ab7fb0a1e1dda6db111b9f042567b104f108` | not stated |
| storieslm-1935 | ladder | 1935 | `suproteem/StoriesLM-v2-1935` | `e8b763213c23d0c40f303abb2488a8b0fd1628e4` | not stated |
| storieslm-1936 | ladder | 1936 | `suproteem/StoriesLM-v2-1936` | `f14b4e656aecccf5821720d577d7102aecfb00b0` | not stated |
| storieslm-1937 | ladder | 1937 | `suproteem/StoriesLM-v2-1937` | `449d846a9b3f8c3ef50c1aa54e58f44d2b3195eb` | not stated |
| storieslm-1938 | ladder | 1938 | `suproteem/StoriesLM-v2-1938` | `307c066bb3062ea2b27fd8645453eb8fd4976de1` | not stated |
| storieslm-1939 | ladder | 1939 | `suproteem/StoriesLM-v2-1939` | `799f8992cb5dd60e5ee6188825a7432a574c7006` | not stated |
| storieslm-1940 | ladder | 1940 | `suproteem/StoriesLM-v2-1940` | `98d080297bda0ba63082898417068d392af670d1` | not stated |
| storieslm-1941 | ladder | 1941 | `suproteem/StoriesLM-v2-1941` | `60c281233fa4fcf7ff64f7485da6d7f2c2f45f3a` | not stated |
| storieslm-1942 | ladder | 1942 | `suproteem/StoriesLM-v2-1942` | `4b65f2404f0f9842db55f02a5a5176c142e5c499` | not stated |
| storieslm-1943 | ladder | 1943 | `suproteem/StoriesLM-v2-1943` | `feafd8230950059d9402ae9169385b3c9dbd84d9` | not stated |
| storieslm-1944 | ladder | 1944 | `suproteem/StoriesLM-v2-1944` | `81a857fbf91effee16bed9c596d36fda87088a93` | not stated |
| storieslm-1945 | ladder | 1945 | `suproteem/StoriesLM-v2-1945` | `96deaf95b8e9db2f6430da6736c91b71aa1c065e` | not stated |
| storieslm-1946 | ladder | 1946 | `suproteem/StoriesLM-v2-1946` | `d8488c188bfc6021e4e27f7c39f27bbbe72e5808` | not stated |
| storieslm-1947 | ladder | 1947 | `suproteem/StoriesLM-v2-1947` | `ece2e96aef5ade7af501aaa41d0eeac1bbffa0ce` | not stated |
| storieslm-1948 | ladder | 1948 | `suproteem/StoriesLM-v2-1948` | `7272f847c639aa56ab213ac2504d08244ff04e3c` | not stated |
| storieslm-1949 | ladder | 1949 | `suproteem/StoriesLM-v2-1949` | `4eb7febfca80ef534c126c2fc6be2e159e773763` | not stated |
| storieslm-1950 | ladder | 1950 | `suproteem/StoriesLM-v2-1950` | `8475450e8194908b6a5b35c3224456c870885b75` | not stated |
| storieslm-1951 | ladder | 1951 | `suproteem/StoriesLM-v2-1951` | `d8ba569d154e9fa76de88c839524bdf8b4ac2448` | not stated |
| storieslm-1952 | ladder | 1952 | `suproteem/StoriesLM-v2-1952` | `3d54f6934d037447f7e75356a1a514885e6e345e` | not stated |
| storieslm-1953 | ladder | 1953 | `suproteem/StoriesLM-v2-1953` | `bc0a916e228eaedebbca4ba6987c8c4224ec3d11` | not stated |
| storieslm-1954 | ladder | 1954 | `suproteem/StoriesLM-v2-1954` | `c8d0211538f6e71c453eb3ace38f13bd40cf0619` | not stated |
| storieslm-1955 | ladder | 1955 | `suproteem/StoriesLM-v2-1955` | `80b0750a21f724d4ff688335a508570f716ad561` | not stated |
| storieslm-1956 | ladder | 1956 | `suproteem/StoriesLM-v2-1956` | `ba162d34ef63c5d1679f717e05c0f37f4965a7e3` | not stated |
| storieslm-1957 | ladder | 1957 | `suproteem/StoriesLM-v2-1957` | `8b10e22212fbcfa075cb72b9df977476dac5ffb4` | not stated |
| storieslm-1958 | ladder | 1958 | `suproteem/StoriesLM-v2-1958` | `e578c41c99d970a1bdde9da4ed07c3bfe87e4126` | not stated |
| ranke-1913-4b | ladder (off) | 1913 | not released | not pinned | not stated |
| ranke-1929-4b | ladder (off) | 1929 | not released | not pinned | not stated |
| ranke-1933-4b | ladder (off) | 1933 | not released | not pinned | not stated |
| ranke-1939-4b | ladder (off) | 1939 | not released | not pinned | not stated |
| ranke-1946-4b | ladder (off) | 1946 | not released | not pinned | not stated |

## 7. Licences

Code: MIT (`LICENSE`). Benchmark items and documentation: CC BY 4.0. Third-party models and tools: see `NOTICE.md`. How to cite: `CITATION.cff`.
