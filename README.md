# Live Preview for Hermes Desktop

**[헤르메스에 설치 · Install in Hermes →](https://angelowounds-oss.github.io/hermes-live-preview/)**　 ·　 [Windows ZIP](https://github.com/angelowounds-oss/hermes-live-preview/releases/download/v1.1.0/Hermes-Live-Preview-1.1.0.zip)　 ·　 [설치 안내 · Setup guide](https://angelowounds-oss.github.io/hermes-live-preview/guide.html)

Preview local HTML, images, code and chat artifacts alongside your conversation. Compare your last two working versions and keep the last good view when a new page fails to start. Available in Korean and English.

파일을 저장하면 헤르메스 오른쪽에 결과가 나타나요. 두 버전을 나란히 비교하고 작업을 이어가며 수정 요청을 보낼 수 있어요.

<p align="center">
  <img src="https://angelowounds-oss.github.io/hermes-live-preview/demo.png" alt="Live preview of an interactive landscape" width="320">
  <img src="https://angelowounds-oss.github.io/hermes-live-preview/compare.png" alt="Comparison of two versions" width="320">
</p>

## 설치하기

1. Hermes Desktop을 설치한 PC에서 **[설치 페이지](https://angelowounds-oss.github.io/hermes-live-preview/?lang=ko)**를 열고 **헤르메스에 설치**를 누르세요.
2. 브라우저에서 헤르메스 열기를 허용하고 앱에서 저장소 이름을 확인하세요. Agent와 Desktop을 모두 선택해 설치하고 플러그인을 켜세요.
3. 로컬 대화에서 입력창 옆 모니터 아이콘을 누르거나 `/livepreview`를 입력하세요. **예제로 먼저 체험하기**를 누르면 폴더 접근 권한 없이 시작할 수 있어요.
4. 본인 작업물은 **프로젝트 폴더 연결**에서 전용 폴더를 선택하세요. 같은 파일을 다시 저장하면 이전 버전과 비교할 수 있어요.

설치 버튼이 열리지 않으면 **Plugins → Install from Git**에 아래 주소를 붙여 넣으세요. 다른 방법으로 이미 같은 이름의 플러그인을 사용하고 있다면 먼저 기존 버전을 확인하세요.

```text
https://github.com/angelowounds-oss/hermes-live-preview
```

## Install

1. On a computer with a recent Hermes Desktop, visit the **[install page](https://angelowounds-oss.github.io/hermes-live-preview/?lang=en)** and select **Install in Hermes**.
2. Allow the browser to open Hermes. Review the repository in the confirmation dialog, select both Agent and Desktop if prompted, and enable the plugin.
3. Use the monitor icon beside the chat input or type `/livepreview` in a local session. Choose **Try the built-in demo** or **Link project folder**.

If the link does not open, use **Plugins → Install from Git** with the repository address above. The plugin uses Hermes folder grants and SandboxedFrame. The optional browser view and slash command require the Python SDK and plugin RPC support included in recent versions of Hermes. No separate Node.js or model installation is required.

## Windows ZIP

**[Windows setup package · v1.1.0](https://github.com/angelowounds-oss/hermes-live-preview/releases/download/v1.1.0/Hermes-Live-Preview-1.1.0.zip)**

배포 ZIP을 모두 풀고 `START.html`을 확인하세요. `Install.cmd` 실행 후 Plugins에서 다시 검색하고 플러그인을 켜세요. 설치 도우미와 예제는 위 ZIP에 포함돼 있어요.

Extract the entire release ZIP, read `START.html`, run `Install.cmd`, then rescan Plugins and enable Live Preview. The release ZIP includes the helpers and an editable **Demo** project. GitHub's **Code → Download ZIP** contains only the Git plugin tree.

## Remove

- **Git** — revoke folder grants and use the plugin removal action in Hermes. Git으로 설치했다면 폴더 권한을 해제하고 헤르메스에서 플러그인을 제거하세요.
- **Windows setup package** — revoke folder grants, disable the plugin, run `Remove.cmd` from the same release, and rescan. The helper moves the matching package to a backup. ZIP으로 설치했다면 폴더 권한을 해제하고 플러그인을 끈 뒤 같은 배포판의 `Remove.cmd`를 실행하세요.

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

Third-party code and notices are listed in THIRD_PARTY.txt. This is an independent community plugin. Track the [community catalog submission](https://github.com/NousResearch/hermes-agent/pull/178743) for the review status.

