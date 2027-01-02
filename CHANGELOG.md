# Changelog

All notable changes to this catalogue are documented here.

## [Unreleased]

### Changed

- Advance the catalogue's API source metadata to OpenAPI 0.9.25 for the
  nullable service-webhook method correction (callBroadcast #714 / PRs
  #788/#790). Canonical JSON SHA-256:
  `39ff1d105e50da0d04ead719b9fb1c06e90fe6fb63c8c2287df3b3fff280881e`;
  YAML SHA-256: `891d787202e4bfec363cc5353dc397c304063b9d56ad7afdcfd72d9721fc02b1`.
  No SDK packages, tags, releases, operations, or runtime behavior are changed;
  existing release pins remain unchanged.
- Advance the catalogue's API source metadata to OpenAPI 0.9.24 for the Balance
  field-description correction (callBroadcast #922 / PR #775). Canonical JSON
  SHA-256: `1b13ef740d5339fbc88f347c3b9e45e3645651fa9f03b093f019736fdc95472d`;
  YAML SHA-256: `aef2d9858456381e726ab8d5f24386ab0671039efdc06a263770b272042bbe9b`.
  No SDK packages, tags, releases, operations, or runtime behavior are changed;
  existing release pins remain unchanged.

## [0.9.22] - 2026-12-27

### Changed

- Update the coordinated REST SDK release to v0.9.22 across all eight languages — a catch-up cut folding in canonical OpenAPI 0.9.20–0.9.22 (SIP Domain MessageWaiting, Voice v2 Recording Configurations, and SIP credential provisioning-code revocation), with 364-operation coverage.
- Refresh the verified source-snapshot table to the exact v0.9.22 release commits and fixture digest `2475aaa6`, and add the current release highlight.
- Update the CLI entry to v0.7.1 (Go SDK v0.9.22) and refresh collections documentation to v0.9.22.

## [0.9.19] - 2026-12-23

### Changed

- Update the coordinated REST SDK release to v0.9.19 across all eight languages, with canonical OpenAPI 0.9.19, 355-operation coverage, and repeatable service-scoped Bindings query parameters.
- Refresh the verified source-snapshot table to the exact v0.9.19 release commits and fixture digest `c205ab88`, and add the current release highlight.
- Refresh collections documentation to v0.9.19.

## [0.9.18] - 2026-12-23

### Changed

- Update the coordinated REST SDK release to v0.9.18 across all eight languages, with canonical OpenAPI 0.9.18, 355-operation coverage, and the Messaging Service nullable URL and response-field updates.
- Refresh the verified source-snapshot table to the exact v0.9.18 release commits and fixture digests, and add the current release highlight.
- Refresh collections documentation to v0.9.18 and correct the separately released RTC SDK reference to v0.8.0.

## [0.9.17] - 2026-12-22

### Changed

- Update the coordinated REST SDK release to v0.9.17 across all eight languages, with canonical OpenAPI 0.9.17, 355-operation coverage, and the archive-deletion 503 and Calls/Days 404 documentation.
- Refresh the verified source-snapshot table to the exact v0.9.17 release commits and fixture digests, and add the current release highlight.

## [0.9.16] - 2026-12-22

### Changed

- Update the coordinated REST SDK release to v0.9.16 across all eight languages, with canonical OpenAPI 0.9.16, 355-operation coverage, and the combined 0.9.14/0.9.15/0.9.16 changes.
- Refresh the verified source-snapshot table to the exact v0.9.16 release commits and fixture digests, and add the current release highlights.
- Point collections documentation to v0.9.16 and record the CLI `main` dependency on Go SDK v0.9.16 without changing the CLI's independent release version.
- Document the corrected provisioning-code example and exact nine-character schema constraint.

## [0.9.13] - 2026-12-22

### Changed

- Update the coordinated REST SDK release to v0.9.13 across all eight languages, with canonical OpenAPI 0.9.13, 350-operation coverage, and the VoiceML SIP Credential provisioning-code extension.
- Refresh the verified source-snapshot table to the exact v0.9.13 release commits and fixture digests, and add the 0.9.12 and 0.9.13 release highlights.
- Point collections documentation to v0.9.13 (350 operations in Postman and Bruno) and record the CLI `main` dependency on Go SDK v0.9.13 without changing the CLI's independent release version.

## [0.9.11] - 2026-12-21

### Changed

- Update the coordinated REST SDK release to v0.9.11 across all eight languages, with release links, registry status, canonical OpenAPI 0.9.11 coverage, and current request-signature notes.
- Refresh the verified source-snapshot table to the exact v0.9.11 release commits and fixture digests; update the Java coordinate, C# .NET 10 floor, and Swift 6.0 floor.
- Point collections documentation to v0.9.11 (346 operations in Postman and Bruno) and record the CLI `main` dependency on Go SDK v0.9.11 without changing the CLI's independent release version.

### Added

- Add the coordinated SDK release preflight and guarded Dependabot queue workflows, with tests for version, CI, tag, and merge-eligibility checks.
- List the VoiceML RTC SDK (`@voicetel.com/voiceml-rtc` 0.4.1) as a separate client / real-time SDK, with its install command, browser bundle, examples, release and licence. The REST SDK count stays at eight. The registry check now also verifies the advertised RTC SDK version on npm.

### Fixed

- npm and Maven Central now serve v0.9.3, so both are removed from `pending-registries.json`. This re-enables the strict registry check, which the scheduled run on 2026-10-19 had failed because Maven caught up.
- README now describes the v0.9.3 transport, coverage and CommonJS fixes as released rather than pending, and updates the Java coordinate and C# local-feed version to 0.9.3.
- The quickstart compile check now builds against the latest SDK release in the release table instead of the API version on the badge.
- `VoiceML` 0.9.3 is now on nuget.org, owned by the `voicetel` organization. The C# install command is `dotnet add package VoiceML`, and the from-source walkthrough moves to the SDK's installation guide. The registry check now verifies the NuGet version and that the package's nuspec names the official repository, instead of asserting the package is absent.

## [0.9.3] - 2026-10-18

### Fixed

- Use the scoped `@voicetel.com/voiceml` npm import and pass Go call parameters by value, with a complete context/error-handling example.
- Document C# source and explicit local-feed installation while `VoiceML` is unavailable on nuget.org.
- Replace obsolete operation totals and resource lists with release-aware coverage, including Pricing, SIP trunking, Conversations, Messaging Services, Voice v1, Routes v2 and Assistants.
- Identify unsupported list/fetch GETs under `/2010-04-01/Accounts/{AccountSid}/Calls/{CallSid}/{Streams,Siprec,Transcriptions}[/{Sid}].json` (HTTP 405 / API code 20004); their SDK removal is pending release. POST start/stop operations remain supported.
- Distinguish SDK v0.9.2 releases from the catalogue v0.9.1 release, registry availability, lagging collections/CLI releases and pending source fixes.

### Added

- Go and TypeScript quickstart compilation checks and read-only registry checks in CI, including a scheduled drift check.

### Security

- Direct npm usage to the official scoped package and C# installation to an explicitly selected local feed.
- Clarify that VoiceML requires VoiceML-issued credentials; Twilio-issued credentials do not work.

### Docs

- Refresh repository/reference links, migration wording, transport descriptions and fictional phone numbers.
- Correct licence information: the catalogue, Ruby and Swift use MIT; the other six SDK repositories carry MIT with Commons Clause terms. No licence texts changed.
- Mark new operations and transport/model/webhook fixes as unreleased rather than attributing them to existing registry packages.
