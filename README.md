# Smallest Log Timing Extractor

Reads the single log file in `/input`, sums every `took=<1-30 digits>ms` value as an exact integer, and writes the total to the matching file in `/output`.

Verified against the kit public examples: ex1=12, ex2=35, ex3=0, p1=47, p2 matches the reference exactly (30-digit values stay exact).

License: MIT.

## License

MIT + NO CLAUDE License (MITNC-1.0) — see [LICENSE](LICENSE). No Claude / Anthropic use permitted.
