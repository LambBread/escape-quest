#!/bin/bash
# This is the install script for Linux. It requires root privileges unless you have given taken ownership of /opt/.

echo 'Copying over files...'
cp -r . /opt/EscapeQuest
read -p $'Add the application to ~/.local/share/applications? (y, n)\n>>> ' userChoice
if [ $userChoice = 'y' ]; then
    mkdir -p ~/.local/share/applications
    cp ./res/EscapeQuest.desktop ~/.local/share/applications
fi
echo 'Finished.'
