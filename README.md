# Live Preview for Hermes Desktop

**Version 1.1.1 · Local Desktop sessions · Hermes Agent 1.1.0 or later**

See a page, screenshot or code file beside the chat that produced it. Compare two working versions, pause updates while inspecting one, or move the preview to a browser. The built-in landscape demo works before you grant access to a folder.

## Try it

1. Enable Live Preview in Plugins. If Hermes shows separate Agent and Desktop switches, enable both.
2. In a local chat, select the monitor icon or type `/livepreview`. Choose **Try the built-in demo**, then **Switch version** and **Compare**.
3. Choose **Link project folder** and select a dedicated folder you trust. Save a change to a page or a linked stylesheet. Set **Latest image** to follow saved renders. Use **Open file** for files in nested directories.

The Desktop half requires SDK folder grants and SandboxedFrame. The agent half uses the Python SDK and session RPCs. This package does not need an extra Node.js installation or API key. It has been tested in an isolated Windows environment. Use the plugin settings to switch languages and to revoke folder access when finished.

## 한국어 안내

헤르메스의 플러그인 관리에서 Live Preview를 켜세요. 로컬 대화의 모니터 아이콘이나 `/livepreview`로 열 수 있어요. **예제로 먼저 체험하기 → 다른 버전 보기 → 비교**를 누르면 폴더 권한 없이 볼 수 있어요. 실제 프로젝트는 신뢰하는 전용 폴더만 연결하세요.

브라우저 보기에는 현재 PC에서만 접근할 수 있는 임시 주소를 사용해요. 선택 기능인 Work Modes 연동은 기본적으로 꺼져 있어요. 제거하려면 폴더 권한을 해제하고 플러그인 관리 화면에서 제거하세요.

## How it works

- A visible panel checks saved versions, including local dependencies. File changes are sampled, so intermediate writes can be combined. The current and previous successful versions live in memory in the open view. Comparison does not roll back project files.
- HTML runs only in an opaque, script-enabled preview frame. Local module imports and import maps, stylesheet links, common images, images in renders / shots / screenshots / outputs, text and selected audio or video resources are supported. No dev server is started for the project. Use the built output of TypeScript, JSX, framework or package-manager projects. Runtime fetches, services, authentication and arbitrary CDNs may be unavailable. Exact three@0.169.0 module and WebGPU imports from unpkg and jsDelivr have packaged offline equivalents.
- Full screen, 16:9 fit, update pause, latest image and version comparison are view controls. Pausing updates does not stop the agent. Saving an invalid page normally leaves the last working view. A valid but visually wrong render is not an error the plugin can reliably detect.
- The **Keep view** setting covers scroll and detected Three.js camera / controls. For custom state expose `window.HermesPreview.capture()` and `window.HermesPreview.restore(data)` in the previewed page. Keep JSON state under 16,000 characters. Do not include secrets. This is not a full game save.
- Project files are read through Hermes folder grants. Text is limited to 4 MiB per file and media to 16 MiB, with a 23 MiB input budget, a 22 MiB rendered budget, and a limit of 180 local dependencies. Lists may be truncated by the host. Choose a file directly if necessary.
- The browser viewer follows the current output while its Hermes panel is open. It opens in the system browser. Use your browser's window controls for a second monitor. Switching source or chat, closing the pane, or disabling the plugin disconnects the mirror. A disconnected browser can retain its last frame until closed. If the companion is unavailable, enable the local agent half and open an existing local conversation.
- Optional Work Modes support is off by default. On the default Windows profile it recognizes the companion's wmjob-wm-*.json format. Use the same project folder in that conversation. The feedback box submits only when you explicitly send or press Ctrl+Enter. It uses chat submit, or the active mode's steer command after a status check.

## Data & permissions

- No telemetry, advertising, hosted backend, self-update, bundled executable or additional model service. The plugin runs no shell commands. Cloud and remote sessions are not supported.
- The plugin uses the Desktop SDK to read project files only under folder grants. Its Python component reads the viewer script and two bundled Three.js source modules from the package. Grant a dedicated folder containing trusted content. A local HTML preview runs that content in an isolated browser context. Do not preview untrusted projects. Selected chat artifacts, file-tool events, per-chat folder handles, selections and display preferences are used. Preferences stay in local SDK storage. The plugin does not write project files or inspect the Hermes chat database. A request you send through the feedback box is handled by your existing agent with its normal permissions.
- When explicitly enabled for a chat, the Windows Work Modes integration scans up to 200 local progress JSON files under the Hermes plugin data directory for ultra-progress to identify the active session. These records can contain task and progress text. It retains only the matching job ID, mode, status, creation time and project path. No job ledger is edited. A project still needs folder access.
- The plugin makes no outbound third-party API calls and uses no credentials. Its Python companion registers the livepreview command and poll, library and mirror RPC handlers. The Browser button requests a temporary loopback-only viewer at 127.0.0.1 on a random port. The standalone page receives a session-specific random key in a URL fragment and requests the selected snapshot only. A background thread serves the packaged viewer and the current snapshot. It accepts no project file paths and stops on close, plugin unload or after 95 seconds without reader or writer activity. No public sharing link is created. Do not share the browser address.
- Remove access in the Hermes plugin's Folder access controls. Unlinking in this view only forgets the chat association.

Third-party code and notices are listed in THIRD_PARTY.txt. This is an independent community plugin.
