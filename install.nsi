;-------------------------------------------------------------------------------
; NSIS Modern User Interface - Professional Installer Script (Admin / Program Files)
; Application: Open Photo Editor
;-------------------------------------------------------------------------------

!include "MUI2.nsh"
!include "WinVer.nsh"
!include "LogicLib.nsh"

;-------------------------------------------------------------------------------
; General Definitions
!define APP_NAME "Open Photo Editor"
!define APP_VERSION "1.0.0"
!define APP_PUBLISHER "Open Studio"
!define APP_EXE "OpenPhotoEditor.exe"
!define SOURCE_DIR "F:\Open Studio\Open Photo Editor\output\OpenPhotoEditor"
!define LICENSE_PATH "F:\Open Studio\Open Photo Editor\LICENSE.txt"
!define ICON_PATH "F:\Open Studio\Open Photo Editor\logo.ico"
!define REG_PATH "Software\${APP_NAME}"
!define UNINST_REG_PATH "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}"

;-------------------------------------------------------------------------------
; Basic Installer Attributes
Name "${APP_NAME} ${APP_VERSION}"
OutFile "Setup.exe"
Unicode True

; Default installation folder (Program Files)
InstallDir "$PROGRAMFILES\${APP_PUBLISHER}\${APP_NAME}"

; Get previous installation folder from HKLM registry if available
InstallDirRegKey HKLM "${REG_PATH}" ""

; Request administrator execution privileges
RequestExecutionLevel admin

;-------------------------------------------------------------------------------
; Interface Settings
!define MUI_ABORTWARNING
!define MUI_ICON "${ICON_PATH}"
!define MUI_UNICON "${ICON_PATH}"

; Option to launch the app directly from the Finish Page
!define MUI_FINISHPAGE_RUN "$INSTDIR\${APP_EXE}"
!define MUI_FINISHPAGE_RUN_TEXT "Launch ${APP_NAME}"

;-------------------------------------------------------------------------------
; Installer & Uninstaller Pages
!insertmacro MUI_PAGE_WELCOME

; License Page with Radio Buttons
!define MUI_LICENSEPAGE_RADIOBUTTONS
!insertmacro MUI_PAGE_LICENSE "${LICENSE_PATH}"

!insertmacro MUI_PAGE_COMPONENTS
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH

!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES

;-------------------------------------------------------------------------------
; Languages
!insertmacro MUI_LANGUAGE "English"

;-------------------------------------------------------------------------------
; OS Version Check Function (Runs BEFORE the installer window opens)
Function .onInit
    Var /GLOBAL OS_NAME
    
    ; Check if Windows version is Windows 7 or higher
    ${IfNot} ${AtLeastWin7}
        ; Read exact current Windows name from Windows Registry
        ReadRegStr $OS_NAME HKLM "SOFTWARE\Microsoft\Windows NT\CurrentVersion" "ProductName"
        
        ; Fallback text if registry key is empty
        ${If} $OS_NAME == ""
            StrCpy $OS_NAME "your current Windows version"
        ${EndIf}
        
        ; Show warning message and abort installation
        MessageBox MB_OK|MB_ICONSTOP "This software is built for Windows 7 or later versions. It is not supported on $OS_NAME."
        Abort
    ${EndIf}
FunctionEnd

;-------------------------------------------------------------------------------
; Main Installation Section (Required)
Section "Open Photo Editor (Required)" SecMain
    SectionIn RO
    SetShellVarContext all
    SetOutPath "$INSTDIR"
    
    ; Copy all files and subfolders recursively from your OpenPhotoEditor folder
    File /r "${SOURCE_DIR}\*.*"
    
    ; Store installation folder in HKLM registry
    WriteRegStr HKLM "${REG_PATH}" "" "$INSTDIR"
    
    ; Create Uninstaller
    WriteUninstaller "$INSTDIR\Uninstall.exe"
    
    ; Register application in Windows Control Panel
    WriteRegStr HKLM "${UNINST_REG_PATH}" "DisplayName" "${APP_NAME}"
    WriteRegStr HKLM "${UNINST_REG_PATH}" "UninstallString" '"$INSTDIR\Uninstall.exe"'
    WriteRegStr HKLM "${UNINST_REG_PATH}" "InstallLocation" "$INSTDIR"
    WriteRegStr HKLM "${UNINST_REG_PATH}" "DisplayIcon" "$INSTDIR\${APP_EXE}"
    WriteRegStr HKLM "${UNINST_REG_PATH}" "Publisher" "${APP_PUBLISHER}"
    WriteRegStr HKLM "${UNINST_REG_PATH}" "DisplayVersion" "${APP_VERSION}"
    WriteRegDWORD HKLM "${UNINST_REG_PATH}" "NoModify" 1
    WriteRegDWORD HKLM "${UNINST_REG_PATH}" "NoRepair" 1
SectionEnd

;-------------------------------------------------------------------------------
; Optional Shortcut Sections (User can check/uncheck these)
Section /o "Desktop Shortcut" SecDesktop
    SetShellVarContext all
    CreateShortcut "$DESKTOP\${APP_NAME}.lnk" "$INSTDIR\${APP_EXE}"
SectionEnd

Section "Start Menu Shortcuts" SecStartMenu
    SetShellVarContext all
    SetOutPath "$INSTDIR"
    CreateDirectory "$SMPROGRAMS\${APP_NAME}"
    CreateShortcut "$SMPROGRAMS\${APP_NAME}\${APP_NAME}.lnk" "$INSTDIR\${APP_EXE}" 0
    CreateShortcut "$SMPROGRAMS\${APP_NAME}\Uninstall.lnk" "$INSTDIR\Uninstall.exe" 0
SectionEnd

;-------------------------------------------------------------------------------
; Component Descriptions
!insertmacro MUI_FUNCTION_DESCRIPTION_BEGIN
    !insertmacro MUI_DESCRIPTION_TEXT ${SecMain} "Install core application files and required libraries."
    !insertmacro MUI_DESCRIPTION_TEXT ${SecDesktop} "Create a shortcut icon on the Desktop."
    !insertmacro MUI_DESCRIPTION_TEXT ${SecStartMenu} "Add program shortcuts to the Windows Start Menu."
!insertmacro MUI_FUNCTION_DESCRIPTION_END

;-------------------------------------------------------------------------------
; Uninstaller Section
Section "Uninstall"
    SetShellVarContext all
    
    ; Remove Shortcuts
    Delete "$DESKTOP\${APP_NAME}.lnk"
    Delete "$SMPROGRAMS\${APP_NAME}\${APP_NAME}.lnk"
    Delete "$SMPROGRAMS\${APP_NAME}\Uninstall.lnk"
    RMDir "$SMPROGRAMS\${APP_NAME}"
    
    ; Remove Registry Entries from HKLM
    DeleteRegKey HKLM "${UNINST_REG_PATH}"
    DeleteRegKey HKLM "${REG_PATH}"
    
    ; Remove the entire installation directory and all its files/subfolders
    RMDir /r "$INSTDIR"
SectionEnd
