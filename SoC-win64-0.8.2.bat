@ECHO OFF 
REM Store current folder
SET CurrentDir=%~dp0

REM Change to Integration folder
CD .\Integration

REM Clean Integration folder
FOR /D %%F in (*) do (
	IF NOT "%%~nF"=="" (
		RMDIR %%~nF
	)
)
FOR %%F in (*.*) do (
	DEL %%F
)

REM Create links to naev repository's folders
FOR /D %%F in (..\..\030-NAEV-Vanilla\naev-v0.8.2+dev-win64\?*) do (
	IF NOT "%%~nF"=="" (
		MKLINK /J  .\%%~nF ..\..\030-NAEV-Vanilla\naev-v0.8.2+dev-win64\%%~nF
	)
)

REM Copy naev repository's files
FOR %%F in (..\..\030-NAEV-Vanilla\naev-v0.8.2+dev-win64\*.*) do (
	COPY /Y "%%F" .
)

REM Use datapath.lua to use local NAEV-data folder
IF EXIST datapath.lua DEL datapath.lua
echo datapath="../appdata-SoC" > datapath.lua

REM Links dat to the SoC-dat repository itelf
RMDIR .\dat
MKLINK /J .\dat ..\Repositories\SoC-dat

REM Actually launch NAEV in SoC-win64 configuration
".\naev-0.8.2+dev-win64.exe"  --devmode --datapath ../appdata-SoC 1> ..\stdout.log 2> ..\stderr.log

REM PAUSE
REM exit

REM Clean Integration folder
FOR /D %%F in (*) do (
	IF NOT "%%~nF"=="" (
		RMDIR .\%%~nF
	)
)
FOR %%F in (*.*) do (
	DEL /F /Q %%F
)

REM Allow examination of logs
REM PAUSE

REM restore current folder
CD %CurrentDir%

