"""Discover a canon cell via polygon-seed walk.

This is a runnable example of the substrate walker canon-discovery loop.
"""
import sys
sys.path.insert(0, '../scripts')

from canon_gen import generate_lore, probe_lore, file_lore

def main():
    seed = 78327904  # known canon-stable seed
    print(f"Walking substrate with seed {seed}...")
    lore = generate_lore(seed=seed, voice="cells_are_scars")
    print(f"Lore generated ({len(lore['text'])} chars)")
    
    print("Probing via JEV oracle...")
    probe = probe_lore(lore)
    print(f"Composite: {probe['composite']:.3f}")
    print(f"  doctrine_anchor: {probe['doctrine_anchor']:.3f}")
    print(f"  canon_worthy: {probe['canon_worthy']:.3f}")
    print(f"  distinct_voice: {probe['distinct_voice']:.3f}")
    
    if probe['composite'] >= 0.7:
        print(f"Filing as canon cell #{lore['rank']}...")
        cell_id = file_lore(lore, probe)
        print(f"✓ Filed as cell {cell_id}")
    else:
        print("Composite below 0.7 threshold — not canon")

if __name__ == "__main__":
    main()
