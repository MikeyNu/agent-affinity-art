# Windows PowerShell, interactive desktop only. No focus stealing, no elevation.
# Coordinates relative to a freshly captured foreground window, in physical pixels.
[CmdletBinding()]
param(
 [Parameter(Mandatory=$true)][ValidateSet('Probe','Capture','Click','Drag','Keys')][string]$Action,
 [long]$Hwnd=0, [string]$TitleContains='', [string]$OutFile='',
 [int]$X=-1,[int]$Y=-1,[int]$EndX=-1,[int]$EndY=-1,[string]$Keys=''
)
$ErrorActionPreference='Stop'
if ($Action -eq 'Probe') {
 Get-AppxPackage -Name '*Affinity*' | Select-Object Name,Version,InstallLocation
 Get-StartApps | Where-Object Name -like '*Affinity*' | Select-Object Name,AppID
 Get-Process | Where-Object { $_.ProcessName -match 'Affinity|Designer' } |
   Select-Object ProcessName,Id,SessionId,MainWindowHandle,MainWindowTitle
 Write-Output ("Current process session: " + (Get-Process -Id $PID).SessionId)
 return
}
if ($Hwnd -le 0 -or [string]::IsNullOrWhiteSpace($TitleContains)) {
 throw 'Supply observed HWND and unique document title fragment from Probe/screenshot.'
}
if (-not [Environment]::UserInteractive) { throw 'Noninteractive session; use verified alternate route.' }
Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.Windows.Forms
Add-Type @'
using System;
using System.Runtime.InteropServices;
public static class AffinityWin {
 [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left,Top,Right,Bottom; }
 [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
 [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr w);
 [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr w);
 [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr w,out RECT r);
 [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr w,out uint p);
 [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
 [DllImport("user32.dll")] public static extern IntPtr SetThreadDpiAwarenessContext(IntPtr ctx);
 [DllImport("user32.dll")] public static extern bool SetCursorPos(int x,int y);
 [DllImport("user32.dll")] public static extern void mouse_event(uint f,uint dx,uint dy,uint data,UIntPtr extra);
}
'@
try { [void][AffinityWin]::SetThreadDpiAwarenessContext([IntPtr](-4)) } catch { [void][AffinityWin]::SetProcessDPIAware() }
$handle=[IntPtr]$Hwnd
function Assert-Target {
 if ([AffinityWin]::GetForegroundWindow() -ne $handle -or
     -not [AffinityWin]::IsWindowVisible($handle) -or [AffinityWin]::IsIconic($handle)) {
   throw 'Target is not the visible foreground window. No action performed.'
 }
 [uint32]$owner=0
 [void][AffinityWin]::GetWindowThreadProcessId($handle,[ref]$owner)
 $p=Get-Process -Id $owner
 if ($p.ProcessName -notmatch 'Affinity|Designer' -or
     $p.SessionId -ne (Get-Process -Id $PID).SessionId -or
     $p.MainWindowHandle -ne $handle -or
     $p.MainWindowTitle.IndexOf($TitleContains,[StringComparison]::OrdinalIgnoreCase) -lt 0) {
   throw 'Window/process/session/title identity mismatch.'
 }
 $rect=New-Object AffinityWin+RECT
 if (-not [AffinityWin]::GetWindowRect($handle,[ref]$rect)) { throw 'Unable to read window bounds.' }
 $screen=[System.Windows.Forms.SystemInformation]::VirtualScreen
 if ($rect.Right -le $rect.Left -or $rect.Bottom -le $rect.Top -or
     $rect.Left -lt $screen.Left -or $rect.Top -lt $screen.Top -or
     $rect.Right -gt $screen.Right -or $rect.Bottom -gt $screen.Bottom) {
   throw 'Window is off-screen or has invalid bounds.'
 }
 return $rect
}
$r=Assert-Target
$w=$r.Right-$r.Left; $h=$r.Bottom-$r.Top
function Assert-Point([int]$px,[int]$py) {
 if ($px -lt 0 -or $py -lt 0 -or $px -ge $w -or $py -ge $h) { throw 'Point outside observed window.' }
}
function Move-Cursor([int]$px,[int]$py) {
 if (-not [AffinityWin]::SetCursorPos($r.Left+$px,$r.Top+$py)) { throw 'Cursor move failed.' }
}
switch ($Action) {
 'Capture' {
   if (-not $OutFile -or -not [IO.Path]::IsPathRooted($OutFile) -or [IO.Path]::GetExtension($OutFile) -ne '.png') { throw 'Supply absolute .png path in existing review folder.' }
   if (Test-Path -LiteralPath $OutFile) { throw 'Refusing overwrite of screenshot.' }
   $bmp=New-Object Drawing.Bitmap($w,$h); $g=[Drawing.Graphics]::FromImage($bmp)
   try {
     $g.CopyFromScreen($r.Left,$r.Top,0,0,$bmp.Size)
     $again=Assert-Target
     if ($again.Left -ne $r.Left -or $again.Top -ne $r.Top -or $again.Right -ne $r.Right -or $again.Bottom -ne $r.Bottom) { throw 'Window moved during capture.' }
     $bmp.Save($OutFile,[Drawing.Imaging.ImageFormat]::Png)
   } finally { $g.Dispose(); $bmp.Dispose() }
   Write-Output "Captured $OutFile ($w x $h). Visually inspect before input."
 }
 'Click' {
   Assert-Point $X $Y; Move-Cursor $X $Y; [void](Assert-Target)
   [AffinityWin]::mouse_event(2,0,0,0,[UIntPtr]::Zero)
   try { Start-Sleep -Milliseconds 60 } finally { [AffinityWin]::mouse_event(4,0,0,0,[UIntPtr]::Zero) }
 }
 'Drag' {
   Assert-Point $X $Y; Assert-Point $EndX $EndY; Move-Cursor $X $Y; [void](Assert-Target)
   [AffinityWin]::mouse_event(2,0,0,0,[UIntPtr]::Zero)
   try { for ($i=1;$i -le 20;$i++) {
     [void](Assert-Target)
     Move-Cursor ([int]($X+($EndX-$X)*$i/20)) ([int]($Y+($EndY-$Y)*$i/20))
     Start-Sleep -Milliseconds 15
   }} finally { [AffinityWin]::mouse_event(4,0,0,0,[UIntPtr]::Zero) }
 }
 'Keys' {
   if ([string]::IsNullOrEmpty($Keys) -or $Keys.Length -gt 80) { throw 'Supply one short verified SendKeys sequence.' }
   [void](Assert-Target); [System.Windows.Forms.SendKeys]::SendWait($Keys)
 }
}
# Input delivery does not establish success. Capture, inspect and verify actual state.
