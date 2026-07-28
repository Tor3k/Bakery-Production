
[Setup]
AppName=Bakery Production
AppVersion=1.0.0
DefaultDirName={autopf}\Bakery Production
DefaultGroupName=Bakery Production
OutputBaseFilename=Bakery Production Setup
Compression=lzma
SolidCompression=yes
SetupIconFile=assets\bakery_icon.ico


[Files]
Source: "dist\Bakery Production\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs


[Icons]
Name: "{group}\Bakery Production"; Filename: "{app}\Bakery Production.exe"
Name: "{commondesktop}\Bakery Production"; Filename: "{app}\Bakery Production.exe"


[Run]
Filename: "{app}\Bakery Production.exe"; Description: "Abrir Bakery Production"; Flags: nowait postinstall skipifsilent