# ShellWave Radio catalog checklist

- [x] Preserve original install URL, repository, plugin ID, storage and services.
- [x] Add ShellWave branding and preserve existing FPP command names through aliases.
- [x] Add six user screenshots, crop local controller identity from header areas.
- [x] Document the network behavior, dependency packages and local audio services.
- [x] FPP static plugin checker (no findings).
- [x] PHP, JS, browser, real MPD, data-preserving upgrade-hook and command-alias checks ([run](https://github.com/ravenridgelights-turtle/After-Show-Hours-Radio/actions/runs/51626720651)).
- [x] FPP 10.6 and current nightly (2026-12-24, commit `51a363c604c1aebefe890a942cf7af179601a04d`) real API, old/new commands, lights-only sequence and native media handoff using official FPP Docker images ([run](https://github.com/ravenridgelights-turtle/After-Show-Hours-Radio/actions/runs/51626720553)).
- [ ] Full Plugin Manager install/uninstall with systemd and actual FPP hardware; Docker tests install the plugin files and start real MPD with a null output, not the production PipeWire systemd services.
- [ ] Physical Pi/Beagle/PipeWire hardware routing confirmation.
- [x] Submitted in Audio, Music & FM/RDS ([issue #346](https://github.com/FalconChristmas/fpp-data/issues/346)); official automated plugin check passed with no blocking findings. Listing [PR #347](https://github.com/FalconChristmas/fpp-data/pull/347) opened for maintainer review.
- [ ] Maintainer approval and merge of [PR #347](https://github.com/FalconChristmas/fpp-data/pull/347); verify Plugin Manager catalog availability afterward.
