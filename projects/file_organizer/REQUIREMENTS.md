# Requirements: file_organizer (featured)

- [ ] Dry-run by default; nothing moves unless `--apply` is passed
- [ ] Rules from `config/rules.example.toml`: by extension, filename pattern, modified date
      (for example `raw/<type>/<yyyy>/<mm>/`)
- [ ] Name collisions never overwrite (add a suffix or short hash)
- [ ] Idempotent: a second run does nothing
- [ ] `manifest.json` of every move, and `--undo` that reverses the last run
- [ ] Summary report: counts per type, skipped files, errors
- [ ] `logging`, not `print`
- [ ] Tests use pytest `tmp_path` (never touch real folders)
- [ ] CI green

## Production path (put in README)
In Azure: files land in an ADLS container, triggered by Event Grid or ADF.
In Databricks: Auto Loader ingests from the landing path.
