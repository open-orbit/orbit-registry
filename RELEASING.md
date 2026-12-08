# Registry releases

Run the validation suite and review changed evidence, preserved identifiers and
schema compatibility. Pin consumers to the reviewed Git commit until a tagged
registry release is approved. Registry versions are independent of specification
versions.

Run `python tools/check.py --snapshot /path/to/new-directory` to generate the
aggregate catalog, bibliography and assessments for offline consumers.
The canonical ORBIT repository records its chosen registry commit and hashes.
Review source changes against downstream requirement references before refreshing
the snapshot. The catalog is evidence for specification review.
