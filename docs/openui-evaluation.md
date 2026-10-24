# OpenUI scaffold and first-message check

Verified locally on 24 October 2026. This is a stock OpenUI agent scaffold, not yet the custom GTM workspace and not deployed to Sites.

## Scaffold

Ran the requested `npx @openuidev/cli@latest create`, using the installed npm runner directly because the workstation's npm wrapper/global cache points at an unavailable drive. Added the documented `--agent-name codex --no-interactive --no-immediate` flags and a checkout-local npm cache. The command exited successfully and created `openui-agent/` with dependencies installed. No existing app files were overwritten.

CLI: **0.6.0**. Default backend: **LangGraph**. Lockfile resolved Next.js **16.4.1**, `@openuidev/react-ui` **0.18.1**, `@openuidev/react-lang` **1.0.1**, and `@langchain/langgraph` **1.5.0**. npm is the package manager; the generated README's pnpm examples should be translated to npm for this checkout.

## Checks actually performed

- Dependency installation succeeded.
- `tsc --noEmit` passed.
- Ran `npm run dev -- --hostname 127.0.0.1`; Next reported ready at **http://127.0.0.1:3000**.
- `GET /` returned **200** and an HTML page containing OpenUI.
- Requested the local page in Codex's browser panel. The native handoff reported queued; browser automation failed to initialize, so interactive rendering was not verified with that tool. The server subsequently recorded the page and frontend-token requests.
- Submitted one chat message directly to the generated local `POST /api/chat` endpoint, using the default model `google/gemini-3.6-flash-free`, a test thread ID, and a normal user message:

  > Create a GTM dashboard for three fictional companies. Clearly label every value as sample data.

- The chat request returned **500**. No successful model response or generated dashboard was observed.
- A production build, streaming response, successful conversation persistence, and tool execution remain unverified. The credential error prevents claiming a functioning end-to-end agent.

## Actual server log

```text
GET / 200
Error: Missing required env var: THESYS_API_KEY
POST /api/frontend-token 500
Error: Missing required env var: THESYS_API_KEY
    at requiredEnv (src/lib/env.ts:3:21)
    at cloudModel (src/agent.ts:37:24)
    at module evaluation (src/agent.ts:69:10)
    at module evaluation (src/app/api/chat/route.ts:1:1)
POST /api/chat 500 in 1023ms
```

The failure occurred during local module initialization, before a model request. No model usage or charge was observed for this check. The scaffold's `DEMO_USER_ID` and `APP_ID` are populated, while `THESYS_API_KEY` is empty. Environment values were not printed.

## Required user step for this default scaffold

The generated [OpenUI agent instructions](../openui-agent/AGENTS.md) state: **"Only the user creates API keys."** In the user's own terminal:

```powershell
cd D:\Github\codex-for-gtm\openui-agent
npx @openuidev/cli@latest generate-api-key
```

This signs in with Thesys and writes the server-only key to the ignored `.env` file. Do not paste the key into chat or commit it. After that, rerun the first-message check and verify streaming and reload persistence. If the dev server has stopped, run `npm run dev` in the same directory. The existing OpenAI setup flow has not yet produced a usable workspace `OPENAI_API_KEY`.

The default stack uses OpenUI Gateway and its own `THESYS_API_KEY`, not a direct OpenAI key. It offers a free default model; paid gateway usage and use of OpenAI credits require the appropriate account configuration. Existing OpenAI API credits are not automatically attached to this scaffold.

## Can this be used in Sites?

**Yes as an integrated UI/agent library; a deployment of this scaffold to Sites is not yet verified.** OpenUI's UI is React-based and its docs support integrating the renderer with an existing app. Its CLI deployment command, however, targets Vercel. It does not create a Sites hosting manifest or connect a native D1 database.

The current scaffold declares a Node.js chat route, uses OpenUI Cloud frontend tokens/history storage, and uses a fixed demo identity. The installed Sites workflow uses its supported Vinext/Cloudflare Worker starter, Sites sign-in, and D1 bindings. A Sites version should:

1. Preserve the supported Sites starter/build integration and import OpenUI's React components and renderer.
2. Adapt and build-test the agent route on the Worker runtime rather than assuming the Node scaffold deploys unchanged.
3. Use Sites identity for authenticated user ownership and D1 for account/evidence/action records. Replace demo identity and adapt conversation storage if using D1 for chat history too.
4. Keep model and Firecrawl credentials in server-side runtime secrets.
5. Verify streaming, tool calls, D1 persistence, and cross-user access controls on the published private Site.

For the user's preference of owned data and existing OpenAI credits, a reasonable target is **Sites + D1 + OpenUI renderer + direct OpenAI inference + existing Firecrawl**. OpenUI documents this direct-provider path; it replaces gateway-specific model configuration and storage. It gives up gateway correction, fallback, and free-model features. This is a recommendation, not an implementation already completed.

## Sources

- [OpenUI getting started](https://www.openui.com/docs/getting-started)
- [CLI reference](https://www.openui.com/docs/api-reference/cli)
- [Existing-app integration](https://www.openui.com/docs/build-agents)
- [OpenUI's direct-provider instructions](https://raw.githubusercontent.com/thesysdev/skills/refs/heads/main/skills/openui/references/direct-provider.md)
- Local scaffold source and lockfile, especially `src/agent.ts`, `src/app/api/chat/route.ts`, `src/app/api/frontend-token/route.ts`, and `src/components/cloud-chat.tsx`.
- Installed Sites skill runtime/storage/identity contracts.
