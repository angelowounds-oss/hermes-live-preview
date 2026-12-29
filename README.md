# Live Preview for Hermes Desktop

**헤르메스에서 저장한 작업물을 바로 확인하세요.** / A local side panel for HTML, images, text, and chat artifacts. English and Korean are included.

## 빠른 시작

1. Windows 배포 ZIP을 모두 풀고 **Install.cmd**를 실행하세요. 설치 위치에 같은 이름의 파일이 있으면 덮어쓰지 않아요. 수동으로 설치하려면 `hermes-live-preview` 폴더를 로컬 Hermes 홈의 `plugins` 안에 넣으세요. 최종 경로는 `plugins/hermes-live-preview/plugin.yaml`이에요.
2. 헤르메스 데스크톱의 **Plugins → Rescan**에서 **Live Preview**를 켜세요. 화면과 에이전트에 스위치가 따로 보이면 둘 다 켜세요. 목록이 갱신되지 않으면 작업을 마친 뒤 앱을 완전히 종료하고 다시 여세요.
3. 채팅 입력창의 모니터 아이콘이나 하단 **실시간 프리뷰**를 누르세요. `/livepreview`도 로컬 대화에서 쓸 수 있어요. 예제로 먼저 체험하거나 **프로젝트 폴더 연결**에서 작업 폴더를 선택하세요.
4. 다른 앱에서 파일을 편집해 저장해 보세요. 같은 파일의 두 번째 정상 화면부터 이전 화면과 비교할 수 있어요. 프로젝트가 여러 개라면 대화별로 연결하세요. 필요한 경우 **파일 열기**로 하위 폴더의 파일을 고를 수 있어요.

**대화별 작업 모드**가 설치된 Windows 사용자는 프리뷰 설정에서 Persistent · Ultra 연결을 직접 켤 수 있어요. 이 기능은 별도 플러그인이 만든 로컬 진행 기록을 이용해요. 작업 모드가 없어도 기본 프리뷰는 동작해요.

**제거**하려면 폴더 권한을 먼저 해제하고 플러그인을 끈 다음 배포 ZIP의 **Remove.cmd**를 실행하세요. 같은 버전의 패키지를 Hermes 홈 안의 백업 폴더로 옮겨요. 설치 파일을 수정했다면 수동으로 백업한 뒤 플러그인 경로 밖으로 옮기세요. Plugins에서 다시 검색하세요. 설정과 프로젝트 파일은 건드리지 않아요.

## Install

Use a local Hermes Desktop build with the plugin SDK, folder grants and SandboxedFrame. Full functionality also needs the bundled Hermes Python SDK and plugin-rpc-v1. No separate Node.js, npm, Python package, model or API key is required.

- **Windows** — extract the whole release ZIP and double-click Install.cmd. It uses the built-in Windows PowerShell and requires no admin rights. If scripts are unavailable, use the manual method without changing system settings.
- **Manual** — copy the single hermes-live-preview directory into the active local Hermes home under plugins. Usually this is `~/.hermes/plugins/hermes-live-preview/`. On Windows the home can also be under `%LOCALAPPDATA%\hermes`. Respect a custom HERMES_HOME. Only install once. The packaged Desktop half is reconciled by Hermes. Do not copy it into desktop-plugins by hand.
- **From Git** — once a repository is published with this package at its root, install that repository through Plugins → Install from Git, then enable it.
- In Hermes Desktop open **Plugins → Rescan**, locate **Live Preview**, and enable it for the local agent and Desktop where separate toggles appear. If needed, restart the app when idle.
- Use the monitor icon, status bar, or `/livepreview`. Try the built-in demo without granting a folder. Then link a dedicated project folder in the appropriate chat. For a quick test link the release's **Demo** folder, edit theme.css or index.html, and save. Use the arrows to change the scene.
- Disable the plugin and revoke any folder grants before uninstalling. The supplied Remove.cmd moves the matching package to a backup beside the plugins directory. For a manual installation move the package out of plugins, then rescan. For Git installs use the Hermes uninstall action.

## How it works

- A visible panel checks saved versions, including local dependencies. File changes are sampled, so intermediate writes can be combined. The current and previous successful versions live in memory in the open view. Comparison does not roll back project files.
- HTML runs only in an opaque, script-enabled preview frame. Local module imports and import maps, stylesheet links, common images, images in renders / shots / screenshots / outputs, text and selected audio or video resources are supported. No dev server is started for the project. Use the built output of TypeScript, JSX, framework or package-manager projects. Runtime fetches, services, authentication and arbitrary CDNs may be unavailable. Exact three@0.169.0 module and WebGPU imports from unpkg and jsDelivr have packaged offline equivalents.
- Full screen, 16:9 fit, update pause, latest image and version comparison are view controls. Pausing updates does not stop the agent. Saving an invalid page normally leaves the last working view. A valid but visually wrong render is not an error the plugin can reliably detect.
- The **Keep view** setting covers scroll and detected Three.js camera / controls. For custom state expose `window.HermesPreview.capture()` and `window.HermesPreview.restore(data)` in the previewed page. Keep JSON state under 16,000 characters. Do not include secrets. This is not a full game save.
- Project files are read through Hermes folder grants. Text is limited to 4 MiB per file and media to 16 MiB, with a 23 MiB input budget, a 22 MiB rendered budget, and a limit of 180 local dependencies. Lists may be truncated by the host. Choose a file directly if necessary.
- The browser viewer follows the current output while its Hermes panel is open. It opens in the system browser. Use your browser's window controls for a second monitor. Switching source or chat, closing the pane, or disabling the plugin disconnects the mirror. A disconnected browser can retain its last frame until closed. If the companion is unavailable, enable the local agent half and open an existing local conversation.
- Optional Work Modes support is off by default. On the default Windows profile it recognizes the companion's wmjob-wm-*.json format. Use the same project folder in that conversation. The feedback box submits only when you explicitly send or press Ctrl+Enter. It uses chat submit, or the active mode's steer command after a status check.

## Data & permissions

- No telemetry, advertising, hosted backend, self-update, bundled executable or additional model service. The Windows helper uses local file operations only, checks SHA-256 values, and never changes Hermes configuration or starts/stops Hermes. Cloud and remote sessions are not supported.
- The plugin reads files only within project folders granted through the SDK. Grant a dedicated folder containing trusted content. A local HTML preview runs that content in an isolated browser context. Do not preview untrusted projects. Selected chat artifacts, file-tool events, per-chat folder handles, selections and display preferences are used. Preferences stay in local SDK storage. The plugin does not write project files or inspect the Hermes chat database.
- When explicitly enabled for a chat, Work Modes integration reads local progress JSON from the Windows Hermes plugin data directory for ultra-progress. It retains only the matching job ID, mode, status, creation time and project path. No job ledger is edited. A project still needs folder access.
- The Browser button requests a temporary loopback-only viewer at 127.0.0.1 on a random port. The standalone page receives a session-specific random key in a URL fragment and requests the selected snapshot only. The service accepts no file paths. It stops on close or after inactivity. No public sharing link is created. Do not share the browser address.
- Remove access in the Hermes plugin's Folder access controls. Unlinking in this view only forgets the chat association. Files and settings belonging to existing local builds are never overwritten by the installer.

Third-party code and notices are listed in THIRD_PARTY.txt. This is an independent community plugin. It has not been submitted to or approved by a catalog.

