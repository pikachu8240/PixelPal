[Setup]
AppId={{7B3C5E1A-4F2D-4A8B-9C61-000000000001}
AppName=Pixel Pal
AppVersion=1.1
AppVerName=Pixel Pal
VersionInfoVersion=1.1.0.0
VersionInfoProductVersion=1.1
VersionInfoProductName=Pixel Pal
UninstallDisplayName=Pixel Pal
AppPublisher=Ahmed Hallawa
DefaultDirName={autopf}\PixelPal
DefaultGroupName=Pixel Pal
PrivilegesRequired=lowest
SetupIconFile=pixelpal.ico
UninstallDisplayIcon={app}\PixelPal.exe
OutputDir=out
OutputBaseFilename=PixelPal_Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
DisableProgramGroupPage=yes
CloseApplications=yes

[Tasks]
Name: "desktopicon"; Description: "Create a Desktop shortcut"; GroupDescription: "Shortcuts:"
Name: "autostart"; Description: "Open Pixel Pal automatically when Windows starts"; GroupDescription: "Startup:"; Flags: unchecked

[Files]
Source: "dist\PixelPal\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autodesktop}\Pixel Pal"; Filename: "{app}\PixelPal.exe"; Tasks: desktopicon
Name: "{autoprograms}\Pixel Pal"; Filename: "{app}\PixelPal.exe"

[Registry]
Root: HKCU; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; ValueType: string; ValueName: "PixelPal"; ValueData: """{app}\PixelPal.exe"""; Flags: uninsdeletevalue; Tasks: autostart

[Run]
Filename: "{app}\PixelPal.exe"; Description: "Launch Pixel Pal"; Flags: nowait postinstall skipifsilent

[Code]
procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
begin
  if CurUninstallStep = usPostUninstall then
    if MsgBox('Also delete your saved data (stats, badges, scores, settings and backups)?' + #13#10 + 'Choose No to keep it for a future install.' + #13#10 + '(A safe copy of your characters and settings stays in Documents\PixelPal_Backup either way.)', mbConfirmation, MB_YESNO or MB_DEFBUTTON2) = IDYES then
    begin
      DeleteFile(ExpandConstant('{app}\pet_data.json'));
      DelTree(ExpandConstant('{userappdata}\PixelPal'), True, True, True);
    end;
end;
