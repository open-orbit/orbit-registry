# Working on the ORBIT Registry

Start with [registry.json](registry.json), locate the category and verify the
entry schema. Preserve stable IDs and move an entry atomically when changing
its category. Never fabricate a release, license or DOI. Read the
[source policy](sources/README.md) and [release procedure](RELEASING.md).
Run `python tools/check.py` before review. Propose normative changes in the
[canonical specification repository](https://github.com/open-orbit/orbit).
