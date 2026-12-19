# BarWizard updates

The update feed for BarWizard, a macOS menu bar organizer.
BarWizard reads `appcast.xml` from here (only if its user allowed update checks) and downloads new versions
from this repo's releases. Every zip carries an EdDSA signature that BarWizard checks before installing it.

This repo holds no source code. Releases are made by `release.sh` in the BarWizard repo as drafts; publishing
one adds it to `appcast.xml` (see `.github/workflows/appcast.yml`).
