# Testing and limitations

"Expected" is what the unchanged script and searches should produce. Fill in "Actual" after running them.

| Test | Expected | Expected false positive | Actual |
|---|---|---|---|
| D1 | .66 flagged, alice not | None | Not run yet |
| D2 | Rows for .66 and .31 | .31 (blog title) | Not run yet |
| D3 | 2 files | tpl_01.php (cache file) | Not run yet |
| D4 | 2 changes | newadmin, if approved | Not run yet |
| D5 | 2 connections | Port 22 backup, if approved | Not run yet |

**Limitations:** data is simulated; a slow or multi-source spray can evade D1; D2 misses POST-body attacks and some encodings; D3 misses edits to existing files; D5 misses traffic on port 443; thresholds are untested on real workloads.
