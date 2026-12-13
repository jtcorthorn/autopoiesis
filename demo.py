"""Try three route observations against fictional data in a temporary folder."""
import tempfile
from pathlib import Path
from routecheck import observe

def main():
    spec = {"version": 1, "routes": [{"id": "handbook", "entry": "start.md",
            "map": "guide.md", "registry": "items.json", "collections": ["items"]}]}
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        (root / "start.md").write_text("[Guide](guide.md)", encoding="utf-8")
        guide = root / "guide.md"
        guide.write_text("See the catalogue.", encoding="utf-8")
        for expected, action in [("INCOMPLETE", "Register unavailable"),
                                 ("GAP", "Register exists but the guide omits it"),
                                 ("PASS", "The guide now links to the register")]:
            if expected == "GAP":
                (root / "items.json").write_text('{"items":["example"]}', encoding="utf-8")
            if expected == "PASS":
                guide.write_text("[Catalogue](items.json)", encoding="utf-8")
            observation = observe(root, spec)
            print(observation["status"], action)
            if observation["status"] != expected:
                raise RuntimeError(observation)

if __name__ == "__main__":
    main()
