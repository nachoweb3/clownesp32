Add-Type @"
using System; using System.Runtime.InteropServices;
public class W { [DllImport("user32.dll")] public static extern bool MoveWindow(IntPtr h,int x,int y,int w,int h2,bool r); }
"@
# just beep, harmless visual placeholder
[Console]::Beep(500,100)
