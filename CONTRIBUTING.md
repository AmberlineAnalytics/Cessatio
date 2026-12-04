# Contributing

Use Python 3.11 or newer. Reproduce a change with the smallest relevant scenario, then run the standard suite from the repository root.

```sh
python3 -m unittest discover -s tests -v
python3 -m pip install .
cessatio run --scenario orphan_spawn --trials 2 --out-dir my-results/smoke
cessatio compare my-results/smoke
```

A new runtime must identify its shutdown target, document its independently observed boundary and clean up resources after partial startup. Measurement changes should include a regression test and any changes to metric or manifest semantics. Keep the core in the standard library. Gate live tests on explicit environment variables. [Adapter contract](SPEC.md#adapter-contract) · [Runtime setup](REPRODUCIBILITY.md)

Submit code and documentation under the project's Apache-2.0 license. Keep guest binaries, raw packet captures and private host details out of source changes. For benchmark submissions, provide anonymized host evidence, exact settings, applicable runtime versions, and manifests for every reported distribution. [License](LICENSE) · [Private vulnerability reporting](SECURITY.md)

To contribute an adapter, subclass `RuntimeAdapter` or an existing implementation, provide a zero-argument constructor and implement the documented lifecycle. Exercise it from a source checkout with `PYTHONPATH="$PWD/examples" cessatio doctor --adapter-spec site_vm:LabVM --live` after configuring its guest. Test startup failures and ambiguous observations as well as normal shutdown. [Minimal adapter](examples/site_vm.py) · [Kata bridge example](examples/kata_fc_bridge.py)

For public results, run `cessatio export my-results` for a preview and use `--out-dir reviewed-results` to produce a review copy. Inspect runtime names, event metadata, network filters and directory names before submitting. Use Discussions for general comparisons and the benchmark-results issue form for a reproducible submission.
