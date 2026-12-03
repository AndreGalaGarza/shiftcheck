# Reproduction

## Fresh clone
```bash
git clone https://github.com/AndreGalaGarza/shiftcheck.git
cd shiftcheck
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
streamlit run app.py          # http://localhost:8501
```
The app and tests need no network after installation; the bundled demo files are
committed.

## Regenerate the demo from the UCI source
```bash
python scripts/build_demo.py --out /tmp/shiftcheck-regen   # downloads and verifies
# or offline, with a manually downloaded copy of the official zip:
python scripts/build_demo.py --source PATH.zip --out /tmp/shiftcheck-regen
for f in data/demo_*; do cmp "$f" "/tmp/shiftcheck-regen/$(basename "$f")" && echo "same $f"; done
```
The source zip must have SHA-256
`f82ac129da2ddd2299391ff6fbae3a6a58b3edcf59ac9d7bd480c00fe453112a`; any other
bytes stop the build, and the expected digest is never updated automatically.
The downloaded copy is cached under git-ignored `data/raw/`.

Pipeline: verify → one encounter per patient (seed 42, sorted by patient and
encounter ID) → outcome-stratified 60/20/20 patient-disjoint split → fit
preprocessing and L2 logistic regression on development only → predict reference
and comparison → draw floor(n/2) of the comparison without replacement with
weight 3 for age ≥ 60.

## Independent numerical check
```bash
python scripts/verify_core.py --write docs/core-verification.md
```

## Owner source review (V7, pending)
Confirm the UCI page, license and attribution; run
`sha256sum` on your own download; review predictor timing in
`data_dictionary.md`.
