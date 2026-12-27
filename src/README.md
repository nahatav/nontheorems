# Search programs

One folder per topic, mostly C and Python, each run on its own. The page in [`problems/`](../problems/README.md) for a
conjecture names the program that searched it and the command used, and the [registry](../registry/README.md) lists the
code for each entry. Programs that read graphs take graph6 on standard input, as written by nauty's `geng`.

Shared tools are in [`tools/`](tools). The reusable searches, such as checking an inequality on every graph in a
range, are in the Python package [`nontheorems/`](../nontheorems) instead.
