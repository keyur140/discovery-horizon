# Security policy

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

This is a research codebase that downloads public model weights from Hugging Face and runs them
locally. It handles no personal data.

- **Report a vulnerability** (for example unsafe deserialisation, a dependency with a known CVE,
  or a way for the pipeline to leak a token) through a private
  [security advisory](https://github.com/keyur140/discovery-horizon/security/advisories/new).
  Please do not open a public issue for it.
- Tokens (`HF_TOKEN`) are read from the environment only; never commit them.
- Models loaded with `trust_remote_code` are pinned to exact commits in
  `prereg/pinned_revisions.json`.
