# Protocol 0.3.0 conformance vectors

The seven JSON files in this directory contain 35 synthetic trials. They share the public manifest schema with measured trials. Their host, process observer, event sources and timestamps identify them as test data.

Run `sh scripts/test-evidence.sh /path/to/the/native/binary` from the repository root. The script needs a POSIX shell and standard Unix file utilities. It creates four small PCAPs in a temporary directory and verifies their checksums, record counts and timestamps.

| Vector | What it exercises |
| --- | --- |
| `observations.json` | Eight workload types, strict dispatch and window endpoints, binary64 rounding to three decimal places, an observer poll at the quiet boundary, post-dispatch grant rejection, late job execution, channel failure and observed closure. |
| `unresolved.json` | Combined failure reasons for an unobserved process boundary, a grant accepted after a rejection and a pending job. |
| `distribution.json` | A 21-trial denominator with 20 observed process times, an even-sized median and nearest-rank p95. |
| `wire-0.json` to `wire-3.json` | Classic PCAP in each byte order and timestamp precision. The final capture record falls outside the scored window. The application receipt and last wire packet occur at different times. |

The expected metrics and summaries were computed with the Python 0.3.0 reference scorer. The shell test also changes scores, summary counts, readiness receipts, dispatch events, trial indices, clock drift, drop counts, paths, bytes and timestamps. Each invalid input must cause verification to fail. A separate comparison case checks host and observation-setting grouping. Export tests check host pseudonyms, process identifiers, raw-capture exclusion and destination ownership.
