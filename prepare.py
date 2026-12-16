from pathlib import Path
import json
from graphs import assignments

p = Path(__file__).with_name("cohort.json")
assert not p.exists(), "Never overwrite a frozen cohort"
p.write_text(
    json.dumps(
        {
            "graphs": assignments(),
            "masks": 9216,
            "primary_two_worker_masks": 8166,
            "secondary_two_worker_masks": 1004,
            "probabilities": ["1/10", "3/10", "1/2", "7/10"],
            "bit_semantics": "1 active worker,0 missing worker; IDs sorted undirected edges",
        },
        indent=2,
    )
    + "\n"
)
