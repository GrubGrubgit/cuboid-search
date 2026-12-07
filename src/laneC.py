"""L3 lane C: hunt NEW modular obstructions for Euler bricks / perfect cuboids.
For modulus m, enumerate all residue triples and record which pass the
face-diagonal-square conditions and the known edge rules. A residue class
that NEVER extends is a candidate lemma; the finite check IS the proof.
Usage: python3 src/laneC.py --mods 16,32,64,3,9,27,5,25,7,11,13
"""
import sys, os, json, argparse
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "kernel"))
import cuboid

def scan(m):
    sq = set((x * x) % m for x in range(m))
    euler = 0
    perfect = 0
    total = 0
    for a in range(m):
        for b in range(m):
            ab = (a * a + b * b) % m
            if ab not in sq:
                continue
            for c in range(m):
                total += 1
                if (b * b + c * c) % m not in sq:
                    continue
                if (a * a + c * c) % m not in sq:
                    continue
                euler += 1
                if (a * a + b * b + c * c) % m in sq:
                    perfect += 1
    return {"m": m, "triples": total, "euler_residues": euler, "perfect_residues": perfect}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mods", default="16,32,64,9,27,25,7,11,13")
    args = ap.parse_args()
    for token in args.mods.split(","):
        m = int(token)
        print(json.dumps(scan(m)), flush=True)

if __name__ == "__main__":
    main()
