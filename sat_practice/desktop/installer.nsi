; Windows installer for Test Day. Build: makensis installer.nsi (after electron-builder --win dir)
Unicode true
!include "MUI2.nsh"
!define APPNAME "Test Day"
!define APPVER "1.0.0"
!define UNKEY "Software\Microsoft\Windows\CurrentVersion\Uninstall\TestDay"

Name "${APPNAME}"
OutFile "dist\Test Day Setup ${APPVER}.exe"
InstallDir "$LOCALAPPDATA\Programs\Test Day"
RequestExecutionLevel user
SetCompressor /SOLID lzma
Icon "build\icon.ico"
UninstallIcon "build\icon.ico"

!define MUI_ICON "build\icon.ico"
!define MUI_UNICON "build\icon.ico"
!define MUI_FINISHPAGE_RUN "$INSTDIR\Test Day.exe"
!define MUI_FINISHPAGE_RUN_TEXT "Open Test Day now"
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "English"

Section "Install"
  SetOutPath "$INSTDIR"
  File /r "dist\win-unpacked\*.*"
  WriteUninstaller "$INSTDIR\Uninstall Test Day.exe"
  CreateShortcut "$DESKTOP\Test Day.lnk" "$INSTDIR\Test Day.exe"
  CreateShortcut "$SMPROGRAMS\Test Day.lnk" "$INSTDIR\Test Day.exe"
  WriteRegStr HKCU "${UNKEY}" "DisplayName" "${APPNAME}"
  WriteRegStr HKCU "${UNKEY}" "DisplayVersion" "${APPVER}"
  WriteRegStr HKCU "${UNKEY}" "DisplayIcon" "$INSTDIR\Test Day.exe"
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
