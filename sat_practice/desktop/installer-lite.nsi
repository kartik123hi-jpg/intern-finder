; Small Windows installer: copies the single-file app and makes a Desktop /
; Start menu shortcut that opens it as its own window (Edge or Chrome --app).
; Build: python3 build.py && makensis installer-lite.nsi
Unicode true
!include "MUI2.nsh"
!define APPNAME "Test Day"
!define UNKEY "Software\Microsoft\Windows\CurrentVersion\Uninstall\TestDayLite"

Name "${APPNAME}"
OutFile "..\Test-Day-Setup.exe"
InstallDir "$LOCALAPPDATA\Programs\Test Day"
RequestExecutionLevel user
SetCompressor /SOLID lzma
Icon "build\icon.ico"
UninstallIcon "build\icon.ico"
Var BROWSER

!define MUI_ICON "build\icon.ico"
!define MUI_UNICON "build\icon.ico"
!define MUI_FINISHPAGE_RUN
!define MUI_FINISHPAGE_RUN_TEXT "Open Test Day now"
!define MUI_FINISHPAGE_RUN_FUNCTION LaunchApp
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "English"

Function FindBrowser
  ReadRegStr $BROWSER HKLM "Software\Microsoft\Windows\CurrentVersion\App Paths\msedge.exe" ""
  IfFileExists "$BROWSER" done
  ReadRegStr $BROWSER HKCU "Software\Microsoft\Windows\CurrentVersion\App Paths\msedge.exe" ""
  IfFileExists "$BROWSER" done
  StrCpy $BROWSER "$PROGRAMFILES32\Microsoft\Edge\Application\msedge.exe"
  IfFileExists "$BROWSER" done
  StrCpy $BROWSER "$PROGRAMFILES64\Microsoft\Edge\Application\msedge.exe"
  IfFileExists "$BROWSER" done
  ReadRegStr $BROWSER HKLM "Software\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe" ""
  IfFileExists "$BROWSER" done
  ReadRegStr $BROWSER HKCU "Software\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe" ""
  IfFileExists "$BROWSER" done
  MessageBox MB_ICONSTOP "Could not find Microsoft Edge or Google Chrome on this computer."
  Abort
  done:
FunctionEnd

Function LaunchApp
  Exec '"$BROWSER" --app="file:///$INSTDIR\index.html" --start-maximized'
FunctionEnd

Section "Install"
  Call FindBrowser
  SetOutPath "$INSTDIR"
  File "..\index.html"
  File "build\icon.ico"
  WriteUninstaller "$INSTDIR\Uninstall Test Day.exe"
  CreateShortcut "$DESKTOP\Test Day.lnk" "$BROWSER" '--app="file:///$INSTDIR\index.html" --start-maximized' "$INSTDIR\icon.ico" 0
  CreateShortcut "$SMPROGRAMS\Test Day.lnk" "$BROWSER" '--app="file:///$INSTDIR\index.html" --start-maximized' "$INSTDIR\icon.ico" 0
  WriteRegStr HKCU "${UNKEY}" "DisplayName" "${APPNAME}"
  WriteRegStr HKCU "${UNKEY}" "DisplayIcon" "$INSTDIR\icon.ico"
  WriteRegStr HKCU "${UNKEY}" "InstallLocation" "$INSTDIR"
  WriteRegStr HKCU "${UNKEY}" "UninstallString" '"$INSTDIR\Uninstall Test Day.exe"'
  WriteRegDWORD HKCU "${UNKEY}" "NoModify" 1
  WriteRegDWORD HKCU "${UNKEY}" "NoRepair" 1
SectionEnd

Section "Uninstall"
  Delete "$DESKTOP\Test Day.lnk"
  Delete "$SMPROGRAMS\Test Day.lnk"
  RMDir /r "$INSTDIR"
  DeleteRegKey HKCU "${UNKEY}"
SectionEnd
