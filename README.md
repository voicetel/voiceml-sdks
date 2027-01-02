# 🎙️ VoiceML SDKs

Official client libraries for the [VoiceML REST API](https://voicetel.com/docs/api/v0.9/voiceml/) — VoiceTel's Twilio-compatible voice, messaging and answering-machine-detection service. Eight hand-written REST SDKs in public repositories, plus a client-side [RTC SDK](#-client--real-time-sdk) for WebRTC calling; see [License](#-license) for their individual terms.

![API](https://img.shields.io/badge/API-v0.9.25-blue)
![Compatibility](https://img.shields.io/badge/Twilio--compatible-wire%20format-orange)
![License](https://img.shields.io/badge/license-MIT-green)
![SDKs](https://img.shields.io/badge/SDKs-8-brightgreen)
![RTC SDK](https://img.shields.io/badge/RTC%20SDK-0.8.0-blue)

## 📚 Table of Contents

- [Why VoiceML](#-why-voiceml)
- [Pick your language](#-pick-your-language)
- [Client / real-time SDK](#-client--real-time-sdk)
- [Releases](#-releases)
- [Tooling](#-tooling)
- [What every SDK gives you](#-what-every-sdk-gives-you)
- [API Documentation](#-api-documentation)
- [Authentication, in 30 seconds](#-authentication-in-30-seconds)
- [Resource groups](#-resource-groups)
- [Twilio-compatible migration](#-twilio-compatible-migration)
- [Versioning](#-versioning)
- [Contributing](#-contributing)
- [License](#-license)

## 💡 Why VoiceML

VoiceML provides a **Twilio-compatible API** for voice and messaging, including account-scoped resources in the `2010-04-01` namespace. Migration uses VoiceML-issued credentials and the VoiceML endpoint; resource coverage and method names are documented in each SDK. Twilio-issued credentials do not authenticate with VoiceML.

These SDKs include VoiceML extensions such as live transcription, per-call SIPREC, `MZ`-prefixed audio forks, `Conference.member_count`, REST-side `<Pay>` session control, and SIP Credential device provisioning codes, with native models and error types in each language.

## 🎯 Pick your language

Each row links to the official SDK source, and every install command selects a published package. Coverage evolves with the OpenAPI document; use each repository's release notes and spec-contract results for the exact source snapshot it supports.

| Language | Repo | Install | Idiomatic style |
|---|---|---|---|
| 🐍 **Python** | [voiceml-python-sdk](https://github.com/voicetel/voiceml-python-sdk) | `pip install voiceml` | `Client` + `AsyncClient`, Pydantic v2, httpx |
| 🟦 **TypeScript / Node** | [voiceml-node-sdk](https://github.com/voicetel/voiceml-node-sdk) | `npm install @voicetel.com/voiceml` | ESM and CommonJS, async-only, `fetch`-based, zero runtime deps |
| 🐹 **Go** | [voiceml-go-sdk](https://github.com/voicetel/voiceml-go-sdk) | `go get github.com/voicetel/voiceml-go-sdk` | `context.Context`, stdlib `net/http`, zero deps |
| ☕ **Java** | [voiceml-java-sdk](https://github.com/voicetel/voiceml-java-sdk) | `com.voicetel:voiceml:0.9.22` | Java 11, `java.net.http`, Jackson, builders |
| 🟪 **C# / .NET** | [voiceml-csharp-sdk](https://github.com/voicetel/voiceml-csharp-sdk) | `dotnet add package VoiceML` | .NET 10+, `async/await`, `System.Text.Json`, no runtime package dependencies |
| 🐘 **PHP** | [voiceml-php-sdk](https://github.com/voicetel/voiceml-php-sdk) | `composer require voicetel/voiceml` | PHP 8.1+, Guzzle 7, typed enums, PSR-4 |
| 💎 **Ruby** | [voiceml-ruby-sdk](https://github.com/voicetel/voiceml-ruby-sdk) | `gem install voiceml` | Ruby 3.3+, stdlib `Net::HTTP`, kwargs, zero runtime gem deps |
| 🦅 **Swift** | [voiceml-swift](https://github.com/voicetel/voiceml-swift) | SwiftPM: `https://github.com/voicetel/voiceml-swift` | Swift 6.0+, `async throws`, `URLSession`, iOS/macOS/tvOS/watchOS/Linux |

The official .NET package is [`VoiceML` on nuget.org](https://www.nuget.org/packages/VoiceML), owned by the `voicetel` organization. To build from source instead, follow the SDK's [installation guide](https://github.com/voicetel/voiceml-csharp-sdk/blob/main/docs/installation.md).

### Verified REST SDK source snapshots

Checked **2026-12-27** against the exact `v0.9.22` release commits below, their successful CI, and each SDK's recorded source-snapshot results. These are source-snapshot results, not live-service behavior claims. The offline fixture count is being re-verified against the regenerated 0.9.22 corpus; the vendored-spec hash and operation counts below are current. A spec version and fixture hash apply only to that row's vendored snapshot, so later canonical changes require fresh verification.

| Language | Verified release commit | Vendored spec / fixture SHA-256 prefix | Contract operations | Offline fixtures |
|---|---|---|---|---|
| 🐍 Python | [`4f0beb6`](https://github.com/voicetel/voiceml-python-sdk/commit/4f0beb682d586d565e1cacadea08cccd0da45760) | 0.9.22 / `2475aaa6` | 364/364, sync and async | re-verify |
| 🟦 TypeScript / Node | [`2a523f6`](https://github.com/voicetel/voiceml-node-sdk/commit/2a523f644f782c98ecf00f68962bd659d584b994) | 0.9.22 / `2475aaa6` | 364/364 | re-verify |
| 🐹 Go | [`dd275b3`](https://github.com/voicetel/voiceml-go-sdk/commit/dd275b32a6442e7e26c35ec2b51c350afd4a6917) | 0.9.22 / `2475aaa6` | 364/364 | re-verify |
| ☕ Java | [`287b748`](https://github.com/voicetel/voiceml-java-sdk/commit/287b74889f6c1c9fc2e6e11526632d6f4f9732e6) | 0.9.22 / `2475aaa6` | 364/364 | re-verify |
| 🟪 C# / .NET | [`df41e84`](https://github.com/voicetel/voiceml-csharp-sdk/commit/df41e8424b1c83b122b94eb850fd274e9f539c82) | 0.9.22 / `2475aaa6` | 364/364 | re-verify on .NET 10 |
| 💎 Ruby | [`d043596`](https://github.com/voicetel/voiceml-ruby-sdk/commit/d043596a707924a1b96b9da69ac287d70faa4a71) | 0.9.22 / `2475aaa6` | 364/364 | re-verify |
| 🐘 PHP | [`1608194`](https://github.com/voicetel/voiceml-php-sdk/commit/160819445ce32172ab09e6acea891f14e5b01d4a) | 0.9.22 / `2475aaa6` | 364/364 | re-verify |
| 🦅 Swift | [`1c29bfc`](https://github.com/voicetel/voiceml-swift/commit/1c29bfc92f26bb684cf097e39da761ee4a493c5d) | 0.9.22 / `2475aaa6` | 364/364 | re-verify |

## 📞 Client / real-time SDK

The REST SDKs above run on your server. For calls from the user's own device, the **VoiceML RTC SDK** is the official TypeScript / JavaScript WebRTC client SDK: SIP over secure WebSocket (WSS) and WebRTC voice calling for web pages, Electron apps, and Capacitor apps, with a strongly typed `Device` and `Call` API. It authenticates with a short-lived VoiceML access token minted on your backend, so no API key or SIP password reaches the client. It is a separate product with its own version line, not a ninth REST SDK.

| Platform | Repo | Install | Idiomatic style |
|---|---|---|---|
| 📞 **Browser / Electron / Capacitor** | [voiceml-rtc-sdk](https://github.com/voicetel/voiceml-rtc-sdk) | `npm install @voicetel.com/voiceml-rtc sip.js@0.21.2` | Strict TypeScript, ESM and CommonJS, `sip.js` 0.21.2 as the sole peer dependency |

Without a bundler, load the pinned browser bundle from jsDelivr, which includes `sip.js` and exposes the global `VoiceML`: `https://cdn.jsdelivr.net/npm/@voicetel.com/voiceml-rtc@0.8.0/dist/browser/voiceml-rtc.min.js`. The same build is also on GitHub Packages as `@voicetel/voiceml-rtc`. Runnable examples (token server, browser quickstart, CDN script tag, React, Electron, Capacitor, TURN relay) are in its [examples](https://github.com/voicetel/voiceml-rtc-sdk/tree/main/examples) folder.

## 🏷️ Releases

For maintainers: run **SDK release preflight** in this repository before tagging a coordinated release. It checks the candidate version files and successful CI on the exact commits of all eight SDKs and rejects reused tags. Tag only the SHAs shown in the successful run, after confirming the SDK-to-spec mapping. After tagging, wait for each publish workflow and check the advertised registries and GitHub Releases before updating this catalogue.

The **SDK Dependabot queue** reports eligible lockfile-only updates on weekdays. To enable squash merges, configure `SDK_QUEUE_TOKEN` with an expiring credential limited to these SDK repositories (Contents write, Pull requests read, Actions read; no admin or ruleset bypass), enforce strict required CI checks on `main`, and set the repository variable `SDK_QUEUE_MODE` to `merge`. Manifest changes, workflow changes, and PRs without successful CI and CodeQL stay under manual review. Keep catalogue `main` protected before attaching a write credential.

Release status checked **2026-12-27**: all eight SDK repositories have a **v0.9.22 GitHub Release**, built against canonical OpenAPI 0.9.22 with 364 covered operations. Version 0.9.22 is published to PyPI, npm, the Go proxy, Maven Central, RubyGems, Packagist and NuGet; SwiftPM uses the same repository tag. This catalogue's own latest GitHub Release is [v0.9.22](https://github.com/voicetel/voiceml-sdks/releases/tag/v0.9.22).

The canonical source snapshot is now OpenAPI 0.9.25 for the nullable
service-webhook method correction (callBroadcast #714 / PRs #788/#790). This
source-only update does not change the published SDK release pins below;
their updates and publication remain separate decisions.

Canonical JSON SHA-256: `39ff1d105e50da0d04ead719b9fb1c06e90fe6fb63c8c2287df3b3fff280881e`;
YAML SHA-256: `891d787202e4bfec363cc5353dc397c304063b9d56ad7afdcfd72d9721fc02b1`.

| Language | Latest release | All releases |
|---|---|---|
| 🐍 Python | [v0.9.22](https://github.com/voicetel/voiceml-python-sdk/releases/tag/v0.9.22) | [history](https://github.com/voicetel/voiceml-python-sdk/releases) |
| 🟦 TypeScript / Node | [v0.9.22](https://github.com/voicetel/voiceml-node-sdk/releases/tag/v0.9.22) | [history](https://github.com/voicetel/voiceml-node-sdk/releases) |
| 🐹 Go | [v0.9.22](https://github.com/voicetel/voiceml-go-sdk/releases/tag/v0.9.22) | [history](https://github.com/voicetel/voiceml-go-sdk/releases) |
| ☕ Java | [v0.9.22](https://github.com/voicetel/voiceml-java-sdk/releases/tag/v0.9.22) | [history](https://github.com/voicetel/voiceml-java-sdk/releases) |
| 🟪 C# / .NET | [v0.9.22](https://github.com/voicetel/voiceml-csharp-sdk/releases/tag/v0.9.22) | [history](https://github.com/voicetel/voiceml-csharp-sdk/releases) |
| 🐘 PHP | [v0.9.22](https://github.com/voicetel/voiceml-php-sdk/releases/tag/v0.9.22) | [history](https://github.com/voicetel/voiceml-php-sdk/releases) |
| 💎 Ruby | [v0.9.22](https://github.com/voicetel/voiceml-ruby-sdk/releases/tag/v0.9.22) | [history](https://github.com/voicetel/voiceml-ruby-sdk/releases) |
| 🦅 Swift | [v0.9.22](https://github.com/voicetel/voiceml-swift/releases/tag/v0.9.22) | [history](https://github.com/voicetel/voiceml-swift/releases) |

The RTC SDK is released separately, outside the coordinated REST release and its preflight. Its latest release is [v0.8.0](https://github.com/voicetel/voiceml-rtc-sdk/releases/tag/v0.8.0) ([history](https://github.com/voicetel/voiceml-rtc-sdk/releases)), published to npm as `@voicetel.com/voiceml-rtc` 0.8.0.

Release highlights:
- **v0.9.22** (2026-12-26) — a catch-up release folding in spec 0.9.20–0.9.22 with 364 covered operations: SIP Domain MessageWaiting fetch/update/delete, Voice v2 Recording Configurations CRUD, and SIP credential provisioning-code revocation.
- **v0.9.19** (2026-12-23) — spec 0.9.19 with 355 covered operations. Service-scoped Bindings now accept repeatable `BindingType` and `Identity` query values, with more precise Conversations error and 202 responses.
- **v0.9.18** (2026-12-23) — spec 0.9.18 with 355 covered operations. Messaging Service URL fields are nullable until named, and responses include `links` and `us_app_to_person_registered`.
- **v0.9.17** (2026-12-22) — spec 0.9.17 with 355 covered operations. Archive deletion (`DELETE /v1/Archives/{Date}/Calls/{Sid}`) is documented as asynchronous (the 204 acknowledges and the archive files are rewritten asynchronously) and gains a 503 response when archive deletion is not configured; `GET /v1/Exports/Calls/Days` documents a 404 response when the deployment has no exported-day store.
- **v0.9.16** (2026-12-22) — spec 0.9.16 with 355 covered operations. This coordinated line includes the 0.9.14 receipt-nullability and `address_configurations` corrections plus 0.9.15's ChannelMetadata fetch, service-scoped User Conversation fetch/update/delete, and webhook `Filters`/`Triggers`/`ReplayAfter` fields. The provisioning-code example now satisfies its own pattern, and the schema declares an exact length of nine characters.
- **v0.9.13** (2026-12-22) — spec 0.9.13 with 350 covered operations. Every SDK exposes the VoiceML SIP Credential provisioning-code extension: `POST …/SIP/CredentialLists/{CredentialListSid}/Credentials/{Sid}/ProvisionCodes.json` accepts `Domain`, supports the optional `Idempotency-Key` header, and returns the single-use, 30-day activation code once. Python already shipped this operation in its 0.9.12 source; 0.9.13 aligns the canonical version and the other seven SDKs.
- **v0.9.12** (2026-12-21) — spec 0.9.12 adds archived-call deletion from Bulk Export and Calls Day export list/fetch operations. See each repository's release notes for language-specific coverage, including Python's early inclusion of the provisioning-code extension.
- **v0.9.11** (2026-12-21) — spec 0.9.11, including the 0.9.10 Message Feedback contract: call update accepts `TimeLimit`; conference participant create accepts `Byoc`; Message Feedback requires `Outcome` (`confirmed` or `unconfirmed`) and documents the current 200/400 responses. `Track`, `Byoc` and `AsyncAmd` documentation is also refreshed. Some SDK request signatures now require the feedback outcome; see the language-specific release notes.
- **v0.9.9** (2026-12-20) — spec 0.9.9: REST recording create accepts `Trim`. This line also records language-specific toolchain updates, including .NET 10 for C# and Go 1.26 for Go; see each SDK's changelog.
- **v0.9.8** (2026-12-20) — spec 0.9.8: broader 346-operation request/response coverage, nullable response handling, idempotency-key support, conference announcement and participant fields, typed incoming-number routing, caller-ID lookup, retention backups, Messaging Service advanced opt-out, recording channel selection, and v1/v2 list pagination. Runtime-floor and breaking changes are listed in each SDK's changelog.
- **v0.7.x and earlier** — calls, conferences, queues, applications, recordings, incoming phone numbers, SMS and REST payment-session control; README consistency updates and model fixes.
- **v0.8.x** — SIP domain, credential-list and IP access-control management, plus Routes v2 SIP-domain region settings.
- **v0.9.1** — Conversations v1 (including service-scoped resources), Voice v1, Routes v2 phone-number region settings, and Assistants v1.
- **v0.9.2** — Messaging Service management, Pricing v1/v2 lookups (including Trunking rates), and separate Conversations/Messaging product hosts with configurable overrides.
- **v0.9.5** (2026-10-21) — spec 0.9.4: `Calls` create accepts `TimeLimit`; conference participant create accepts `ConferenceStatusCallback*`; conference recording update accepts `PauseBehavior`; `Applications` create/update accept the `Sms*` webhook set and `PublicApplicationConnectEnabled`; `Messages` create accepts `SendAt`/`ScheduleType` for scheduled sends; transcription start gains `SpeechModel`/`EnableAutomaticPunctuation`/`IntelligenceService` and its callback field is renamed to the server's `StatusCallbackUrl`. All were fields the server already honored.
- **v0.9.4** (2026-10-21) — spec 0.9.3: IncomingPhoneNumbers create/update accept `StatusCallback`/`StatusCallbackMethod`/`VoiceApplicationSid`, and OutgoingCallerIds create (caller-ID verification) accepts `CallDelay`/`Extension`/`StatusCallback`/`StatusCallbackMethod` — fields the server already honored but the SDKs could not send.
- **v0.9.3** (2026-10-18) — correctness release: list iteration now follows the server's page links (the previous page-counter loop never terminated against the current API), POSTs are no longer replayed after timeouts or 5xx, per-call GETs the API retired are removed, credentials are kept out of default object dumps and storage redirects, and every SDK gained ~40 operations (333/333 against that release's 333-operation spec snapshot, enforced by committed contract tests) plus webhook signature validation. See each repository's release notes for endpoint-precise breaking changes.

## 🛠️ Tooling

| Tool | Repo | Purpose |
|---|---|---|
| **CLI** | [voiceml-cli](https://github.com/voicetel/voiceml-cli) | Interactive REPL + `-x` one-shot commands for a subset of the API. Independent release line; latest GitHub Release is [v0.7.1](https://github.com/voicetel/voiceml-cli/releases/tag/v0.7.1), built against Go SDK v0.9.22. The historical pre-rename v0.6.3, v0.6.4, and v0.6.6 releases are retracted, so `go install …@latest` resolves the current release. |
| **Collections** | [voiceml-api-collections](https://github.com/voicetel/voiceml-api-collections) | Postman v2.1 + Bruno requests. The [v0.9.22 release](https://github.com/voicetel/voiceml-api-collections/releases/tag/v0.9.22) is regenerated for canonical OpenAPI 0.9.22, covers all 364 operations in both formats, and preserves per-product host variables and spec-correct form bodies. |

## ✨ What every SDK gives you

- **Native request/response models** and resource-oriented methods, with per-language naming.
- **VoiceML HTTP Basic authentication**, with `auth_token` / `authToken` aliases for migration-compatible constructor usage.
- **Structured API errors** exposing HTTP status, API code and `more_info` where supplied. Go uses error helpers; class-based SDKs use their documented exception hierarchies.
- **Endpoint-specific encoding**: form-urlencoded account-resource writes and JSON for endpoints that declare JSON, including Assistants.
- **Configurable HTTP clients, timeouts and retries**, plus list and recording-audio helpers. Exact behavior depends on the installed release.

Since v0.9.3, every SDK follows server-provided continuation links rather than page counters; retries GET/HEAD/DELETE/PUT on retryable status/transport failures; and retries POST/PATCH only on 429 or connection-establishment failures where nothing was sent. It parses HTTP-date `Retry-After` with a 60-second cap and uses full-jitter backoff (0.5-second base, 8-second ceiling; default two retries). Downloads strip credentials on cross-origin redirects and refuse HTTPS-to-HTTP redirects. Releases before v0.9.3 do not have these fixes.

## 📖 API Documentation

- **Reference docs:** [voicetel.com/docs/api/v0.9/voiceml/](https://voicetel.com/docs/api/v0.9/voiceml/)
- **Validator:** [voicetel.com/voiceml/validator/](https://voicetel.com/voiceml/validator/)
- **SDK catalogue:** [voicetel.com/docs/voiceml-sdks/](https://voicetel.com/docs/voiceml-sdks/)
- **SDK source:** the official GitHub repositories in [Pick your language](#-pick-your-language); this catalogue is maintained at [voicetel/voiceml-sdks](https://github.com/voicetel/voiceml-sdks).

## 🔑 Authentication, in 30 seconds

VoiceML uses **HTTP Basic auth**:

- **Username** = your VoiceML `AccountSid` (literal `AC` + 32 hex characters).
- **Password** = your VoiceML API key (`auth_token` / `authToken` is only an SDK argument alias).

Twilio-issued credentials do **not** work. Replace the sample AccountSid and key below with your VoiceML credentials, and replace the fictional phone numbers and example TwiML URL before running. These examples create an outbound call; verification compiles or mocks them without calling production.

```python
# Python
from voiceml import Client
from voiceml.models import CreateCallRequest

with Client(account_sid="AC00000000000000000000000000000001", api_key="your-voiceml-api-key") as c:
    call = c.calls.create(CreateCallRequest(
        to="+14155550100", from_="+14155550101", url="https://example.com/twiml",
    ))
```

```ts
// TypeScript / Node
import { Client } from '@voicetel.com/voiceml';

const c = new Client({ accountSid: 'AC00000000000000000000000000000001', apiKey: 'your-voiceml-api-key' });
const call = await c.calls.create({
  To: '+14155550100', From: '+14155550101', Url: 'https://example.com/twiml',
});
```

```go
package main

import (
    "context"
    "fmt"
    "log"

    voiceml "github.com/voicetel/voiceml-go-sdk"
)

func main() {
    c, err := voiceml.NewClient(voiceml.ClientOptions{
        AccountSid: "AC00000000000000000000000000000001", APIKey: "your-voiceml-api-key",
    })
    if err != nil {
        log.Fatal(err)
    }
    call, err := c.Calls.Create(context.Background(), voiceml.CreateCallParams{
        To: "+14155550100", From: "+14155550101", URL: voiceml.String("https://example.com/twiml"),
    })
    if err != nil {
        log.Fatal(err)
    }
    fmt.Println(call.Sid)
}
```

```java
// Java
import com.voicetel.voiceml.VoicemlClient;
import com.voicetel.voiceml.models.CreateCallRequest;

VoicemlClient c = VoicemlClient.builder()
    .accountSid("AC00000000000000000000000000000001").apiKey("your-voiceml-api-key").build();
var call = c.calls().create(CreateCallRequest.builder()
    .to("+14155550100").from("+14155550101").url("https://example.com/twiml").build());
```

```csharp
// C# / .NET
using VoiceML;
using VoiceML.Models;

using var client = new VoiceMLClient(new ClientOptions {
    AccountSid = "AC00000000000000000000000000000001", ApiKey = "your-voiceml-api-key",
});
var call = await client.Calls.CreateAsync(new CreateCallRequest {
    To = "+14155550100", From = "+14155550101", Url = "https://example.com/twiml",
});
```

```php
<?php
// PHP
require __DIR__ . '/vendor/autoload.php';

use VoiceML\Client;
use VoiceML\Model\CreateCallRequest;

$c = new Client(accountSid: 'AC00000000000000000000000000000001', apiKey: 'your-voiceml-api-key');
$call = $c->calls->create(new CreateCallRequest(
    to: '+14155550100', from: '+14155550101', url: 'https://example.com/twiml',
));
```

```ruby
# Ruby
require 'voiceml'

c = VoiceML::Client.new(account_sid: 'AC00000000000000000000000000000001', api_key: 'your-voiceml-api-key')
call = c.calls.create(to: '+14155550100', from: '+14155550101', url: 'https://example.com/twiml')
```

```swift
// Swift
import VoiceML

let c = try VoiceMLClient(options: .init(accountSid: "AC00000000000000000000000000000001", apiKey: "your-voiceml-api-key"))
let call = try await c.calls.create(.init(to: "+14155550100", from: "+14155550101", url: "https://example.com/twiml"))
```

## 🧩 Resource groups

Resource names below are conceptual: Python/Ruby use snake_case, TypeScript/PHP/Swift use camelCase, C#/Go use exported members, and Java uses accessor methods. The first column is what v0.9.2 shipped for each resource family; the second is what v0.9.3 added or fixed. This release history is not a current coverage guarantee; use [Verified REST SDK source snapshots](#verified-rest-sdk-source-snapshots) for exact commits, spec snapshots and counts.

| Resource group | Through v0.9.2 | Added or fixed in v0.9.3 |
|---|---|---|
| Calls | Create, fetch, list, update, delete; call recordings; start/stop Streams, SIPREC and live Transcriptions; notifications, events, payment sessions, user-defined-message stub | Remove unsupported GETs below; request/model and transport fixes |
| Conferences | List, fetch, end; participants; recording list/fetch/update/delete | Start conference recording |
| Messages | SMS create/fetch/list/update/delete | MMS request fields and message-media list/fetch/delete |
| Queues | Queue management and member list/peek/dequeue | Continuation-link pagination fixes |
| Applications | Stored TwiML and callback configuration | SMS/delivery callback fields |
| Recordings and recorded transcriptions | Account recording list, metadata/audio fetch, delete | Account- and recording-scoped recorded-transcription list/fetch/delete; download fixes |
| Incoming phone numbers | Number management and Local/Mobile/TollFree variants | SMS routing fields and corrected list/request models |
| Accounts and balance | — | Fetch/update authenticated account; fetch balance |
| Outgoing caller IDs | — | Verify, list, fetch, update, delete |
| Usage records | — | List and named date windows |
| Notifications and exports | Account notification log | Daily event-log archive list/download |
| SIP | Domains, credential lists/credentials, IP ACLs/addresses, domain mappings for calls and registrations | Live SIP-registration listing |
| Voice v1 | BYOC trunks, connection policies/targets, dialing-permission settings, source-IP mappings, IP records | Model, path and transport fixes |
| Routes v2 | Inbound processing regions for SIP domains and phone numbers | Path-encoding fixes |
| Pricing v1/v2 | Read-only Voice, Messaging, Phone Numbers and Trunking country/number rate lookups | Path/model fixes |
| Conversations v1 | Conversations, messages, participants, receipts, webhooks, roles, users, credentials, configuration, services and service-scoped resources | Continuation-link and model fixes |
| Messaging v1 Services | Service create/list/fetch/update/delete on the messaging host | Service phone-number sender-pool list/add/fetch/remove |
| Assistants v1 | Assistants, tools, knowledge/status/chunks, sessions/messages, feedback and policies | Corrected list/request models |
| Diagnostics | `/health`, `/openapi.json` | Credential-less transport helpers; `/openapi.yaml`, `/openapi.yml` |

**Unsupported call-subresource GETs:** the server returns HTTP **405**, API code **20004**, for list/fetch at `/2010-04-01/Accounts/{AccountSid}/Calls/{CallSid}/Streams.json`, `/Streams/{Sid}.json`, `/Siprec.json`, `/Siprec/{Sid}.json`, `/Transcriptions.json` and `/Transcriptions/{Sid}.json` (all under that call prefix). v0.9.3 removed those methods from every SDK. Use the supported POST start/stop operations; recorded-transcription retrieval is a separate resource.

Conversations requests use `https://conversations.voicetel.com`; Messaging Service requests use `https://messaging.voicetel.com`. Other resources use `https://voiceml.voicetel.com`. Product-base-URL overrides are available for custom deployments; see the SDK-specific option names.

## 🔁 Twilio-compatible migration

Migration changes credentials, endpoint configuration and SDK method usage. For example, the VoiceML Python client accepts `auth_token` as an alias, but its value must be your **VoiceML API key**:

```python
from voiceml import Client

with Client(account_sid="AC00000000000000000000000000000001", auth_token="your-voiceml-api-key") as client:
    pass  # Use VoiceML resource methods here; api_key= also works.
```

Method names follow each language's resource map, such as `client.calls.create(...)`. Review supported fields and response models in the selected SDK before migrating an application.

VoiceML-specific details:
- `Conference.member_count` on the live conference response.
- `Stream` sids are `MZ`-prefixed; `Siprec` is `SR`; `Transcription` is `RT`.
- Live-transcription start requests select an engine and language; do not rely on those request fields being echoed in the response.
- Error helpers expose `more_info` when the server supplies a documentation URL.

Scope and limitations:
- Studio, Flex and Verify are outside this catalogue's API scope. Pricing lookups, SIP trunking configuration, Conversations and Messaging Services are included as described above; this is not a claim of support for every Twilio product or operation.
- `POST /Calls/{Sid}/UserDefinedMessages` returns 501 (mounted as a compat stub).
- Current conference update request models support `Status=completed` and the `AnnounceUrl` / `AnnounceMethod` announcement fields.

Every SDK's README lists the per-language nuances.

## 🔢 Versioning

- Latest **coordinated SDK release**: **v0.9.22** (published to PyPI, npm, the Go proxy, Maven Central, RubyGems, Packagist and NuGet; SwiftPM uses the repository tag). This catalogue's latest release is **v0.9.22**.
- The eight language SDKs track the API spec version together at release time. The RTC SDK and the CLI have their own version lines; collections and catalogue releases can lag.
- A spec version alone does not establish operation coverage: the document can change before the next version cut. Match coverage claims to a dated spec snapshot and a passing contract test, and check Unreleased changes separately from published packages.
- The public API reference is at [voicetel.com/docs/api/v0.9/voiceml/](https://voicetel.com/docs/api/v0.9/voiceml/). The path uses major.minor, so patch releases stay on `/v0.9/`.

## 🤝 Contributing

Each repo has its own contribution rules in its `README`. In general:

- Open an issue on the affected SDK's repo describing the change.
- Send a PR against `main` in the affected repository and run its documented checks.
- Bugs that span multiple SDKs (spec drift, model mistakes) should be reported here in `voicetel/voiceml-sdks` and we'll fan them out.

Catalogue CI checks links, advertised registry versions, and compilation of the Go and TypeScript quickstarts. Run `python3 scripts/check_examples.py --scratch /tmp/voiceml-catalogue-check` locally; optional `--go-module` and `--typescript-package` arguments verify a local SDK checkout/build without modifying it. Registry verification is read-only: `python3 scripts/check_registries.py`. The catalogue ships documentation, not an SDK package.

## 📄 License

This catalogue is licensed under the **MIT License**: see [LICENSE](LICENSE). SDK terms are separate. As checked on 2026-10-17:

- **Python, TypeScript, Go, Java, C# and PHP** carry **MIT with Commons Clause** terms in their repository `LICENSE` files.
- **Ruby and Swift** carry plain **MIT** licences.
- The **RTC SDK** carries **MIT with Commons Clause** terms (checked 2026-12-20).

Read the `LICENSE` in the specific SDK repository linked above; a registry badge or package metadata is not a substitute for that text.

---

| Sponsor | Contribution |
|---------|--------------|
| [VoiceTel Communications](https://voicetel.com) | Primary development and production hosting |
