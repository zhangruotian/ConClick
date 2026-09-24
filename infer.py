import argparse
import json

from conclick import ConClick


parser = argparse.ArgumentParser(description="Ground one GUI instruction.")
parser.add_argument("--model", default="ruotian/ConClick-8B")
parser.add_argument("--image", required=True)
parser.add_argument("--instruction", required=True)
parser.add_argument("--reclick", action="store_true")
args = parser.parse_args()

grounder = ConClick(args.model)
print(json.dumps(grounder.predict(args.image, args.instruction, reclick=args.reclick), indent=2))
