@echo off

set /p "location=Enter location of portable apps... "
xcopy /e . "%location%\EscapeQuest"
echo Create a shortcut to %location%\EscapeQuest to finish installation.
