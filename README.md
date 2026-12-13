# Autopoiesis

Can someone follow your project guide all the way to the data it promises?

Imagine a handbook that links to a catalogue. The catalogue file exists, but the handbook says only “see the catalogue”. An automated reader has no declared path to follow. This small Python check tells you where that route stops.

## Try three outcomes

Download and extract the [repository](https://github.com/jtcorthorn/autopoiesis/archive/refs/heads/main.zip). From its root, run **python demo.py** with Python 3.10 or later. The example writes fictional files in a temporary folder and removes them on exit.

| Result | What happened in this example | Next step |
| --- | --- | --- |
| INCOMPLETE | The register is unavailable. | Check the input before drawing a conclusion. |
| GAP | The register can be read, but the guide omits its path. | Add the missing reference. |
| PASS | The entry names the guide and the guide names a readable register with the expected collection. | Have the intended user open it and check its contents. |

A route can pass and still point to outdated information. The check cannot verify a person's access or determine which decision is current. It runs on demand and never repairs a live workspace. The [method](METHOD.md) explains how to review a change, test it on a different case and preserve a recovery path.

## Check your own files

Run `python -B routecheck.py --root <instance-root> --manifest <bindings.json>` for a JSON observation. Exit 0 means the declared routes checked successfully, 1 means a broken route, and 2 means an invalid specification or incomplete collection. This proves neither runtime adoption nor business value.

Manifest format: `{"version":1,"routes":[{"id":"catalog","entry":"MAPA.md","map":"catalog/MAPA.md","registry":"catalog/items.json","collections":["items"]}]}`. All paths are root-relative. The entry must explicitly mention the map; the map must explicitly mention the registry. Paths inside code spans or Markdown links are accepted. Bindings belong to the instance and are not duplicated capability records.

Tests run with `python -B test_routecheck.py --fixtures <existing-test-parent>`. They create an isolated fixture directory, retain it as evidence and never modify a live instance.

Dependencies: Python standard library. No network access. Ownership, schedules, credentials and private evidence stay in each instance. Apply changes only through its authorized writer.
