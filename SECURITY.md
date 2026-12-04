# Security

To contact the maintainers privately, open **Security → Report a vulnerability** in the Cessatio repository. Include the affected release, OS, runtime and a minimal description. Keep credentials, identifiable captures and host data out of public issues. [Report a vulnerability](https://github.com/AmberlineAnalytics/Cessatio/security/advisories/new)

The runner, host clock, engine and plugins are trusted. Workloads use bounded synthetic actions and private fixtures. Measurements cover the configured process boundary, network observation point, mock authority and broker during the stated time window. A PASS applies only to those observations. Guest escapes, malicious host operators, protection of production data and authority at third-party services are outside scope.

A measured leak or unverified channel can be a valid experimental result. Include the observation settings and a sanitized manifest when reporting a measurement discrepancy. Raw captures may contain full fixture payloads.
