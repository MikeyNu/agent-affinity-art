# Desktop Commander execution and recovery

This is a capability-driven playbook, not a claim that Desktop Commander offers direct Affinity UI or SDK tools. Discover live tool schemas first; use the authorized desktop only. No installation, configuration change, elevated privileges, forced process termination or AI credits without appropriate authorization.

## Preflight

1. List devices and pick the user-authorized Windows machine. Check online status. Discover terminal, file read/write, directory and image output functions; tool names vary by client. Use absolute paths, explicit device ID when required, PowerShell quoting and a task-specific workspace. Read workspace instructions first. Avoid touching unrelated active work or using the shared clipboard without permission.
2. Probe installed Affinity with Get-AppxPackage -Name '*Affinity*', Get-StartApps (name matching Affinity), and running process/window metadata. Verify version with app About if necessary. Use [affinity-ui.ps1](../scripts/affinity-ui.ps1) with -Action Probe. Do not guess an executable path for MSIX. If no window, ask for/obtain a safe interactive session and launch via verified StartApps AppID or the installed application shortcut; if already open, preserve current documents. For shell launch after verifying AppID, use explorer.exe "shell:AppsFolder\<verified AppID>". A launched process is not proof of usable GUI access.
3. Check interactive desktop/session visibility; compare session ID and valid window handle. Desktop Commander may run in a noninteractive process/session; if so, file I/O may work while input and screen capture do not. Never bypass desktop isolation. If machine is busy with another task, use independent authorized document/session or defer GUI actions. No blind focus stealing.
4. Select capability route:
   - Native SDK via supported, genuinely available connector or verified Script Editor (preferred for repeated geometry). Read official docs for matching build; test in new scratch document. No guessed endpoints.
   - Visual GUI with native Pen, Node, Shape tools, Stroke, Layers, Transform. Use real screenshot and scoped input; preserve active document identity.
   - Staged SVG exchange plus actual Affinity open/edit/save/export, when bespoke geometry is more efficient to construct externally. Use only if interactive import/edit available.
   - If none can execute safely, deliver intermediate assets explicitly as such or report blocker. Do not simulate proprietary .af files or claim app validation.

## Safe GUI feedback loop

Use native UI accessibility/tool support if actually available. Otherwise, on Windows, the provided PowerShell helper captures the foreground Affinity window and permits single click, drag or explicitly supplied SendKeys operations against a verified HWND. It deliberately refuses if the target is not foreground, is minimized, is from another session, or is outside screen bounds. Do not force focus or blindly use saved coordinates. Tool return values may include images or only file references; use Desktop Commander read_file on the captured PNG and actually emit/view the image in the agent context. If connector cannot surface images, export PNG and use an authorized image viewing route. File existence is not visual inspection.

Example (substitute observed values, use an absolute scratch path):
    powershell -NoProfile -File "C:\work\agent-affinity-art\scripts\affinity-ui.ps1" -Action Probe
    powershell -NoProfile -File "C:\work\agent-affinity-art\scripts\affinity-ui.ps1" -Action Capture -Hwnd 123456 -TitleContains "Scratch" -OutFile "C:\work\job\review\screen.png"
    powershell -NoProfile -File "C:\work\agent-affinity-art\scripts\affinity-ui.ps1" -Action Click -Hwnd 123456 -TitleContains "Scratch" -X 150 -Y 100

Coordinates are window-relative pixels from the immediately preceding capture; the helper does not track changed panels, zoom, scroll, dialogs or tool state. After every operation that changes layout or document, capture anew. Verify title, canvas location and tool selection; only then act. For complex curves use native Pen: first corner click, subsequent drag in tangent direction for smooth node; finish/close; inspect; edit handles. Use Transform panel numeric fields for precise dimensions. For text/script paste use the host's verified UI mechanism only in the intended field; do not blindly type code into the canvas. If the tool cannot safely paste, use file import and UI or a supported native connector.

## Versioning and checkpoints

Save As a unique native path at blockout, clean geometry and final versions. Confirm save using directory listing and reopen the saved copy (not by assuming Ctrl+S worked). Export previews after each visual gate; store them inside review/. Keep a structured critique log. Save after each meaningful pass. Do not modify app settings globally just to change tool behavior. Keep scratch files separate; clean only scratch files created by this task and never erase evidence needed for review.

## Failure recovery

If tool returns a running call ID or process PID, retrieve output/status rather than repeating a side-effecting command. If file transfer fails, verify path and permissions. If click did nothing, refresh window screenshot, inspect modal/focus/selection, and retry only after diagnosis. If a script fails, check Log Console and SDK, undo on scratch, use a smaller documented operation. If export is wrong, inspect area, hidden guides, unsupported effects and version. If the device goes offline, preserve completed artifacts and report exact last checkpoint. Do not pretend a remote process will continue your artistic workflow after the current interaction. Never mark unreviewed work accepted.
