#!/bin/bash
# Register the new names at the next operator-approved FPPD restart.
# The old commands, data, services and callback remain compatible.
. "${FPPDIR:-/opt/fpp}/scripts/common"
setSetting restartFlag 1
echo "ShellWave Radio 1.3.0 updated. Existing stations and scheduled commands are preserved."
echo "Refresh the radio page. Restart FPPD when your show is idle to register the new command names."
echo "No audio services or controller reboot were requested."
