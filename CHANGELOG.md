# Changelog

All notable changes to this proposal repository are documented here. Format
follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). This repo
tracks a proposal filed upstream
([open-telemetry/semantic-conventions-genai#291](https://github.com/open-telemetry/semantic-conventions-genai/pull/291),
issue [#180](https://github.com/open-telemetry/semantic-conventions-genai/issues/180)),
so entries are dated by proposal milestone rather than release version.

## [Unreleased]

### Added

- This changelog.
- `extensions/org.opena2a/`: five vendor attributes, not filed upstream
  (`org.opena2a.session.label`, `org.opena2a.data.labels_accessed`,
  `org.opena2a.grant.id`, `org.opena2a.egress.decision`,
  `org.opena2a.threat.technique_id`) at stability `development`, each citing
  the AAP or AI Agent Threat Matrix section that defines its value; one example
  span; a relation table measured against semantic-conventions v1.44.0; and a
  consistency check with tests. The filed proposal in `registry/` is unchanged.
- Top-level README section pointing to `extensions/org.opena2a/`. (#4)
- Failing-case tests for every check in `extensions/org.opena2a/check.py`,
  including its exit code. (#4)

### Changed

- `extensions/org.opena2a/`: the registry note and README explain why
  `org.opena2a.session.label` keeps a singular name for an array value; the
  README states label-set ordering as a SHOULD, matching the registry, and
  places `fga.outcome` in issue #180 (deferred from #291). (#4)
- The top-level README is shorter and opens with the attribute list and a
  link to `registry/agent.yaml`. Its "What this is" and "Framing" sections
  moved, as written, to the new `docs/framing.md`; its "Reference
  implementation" section and the full "Try it" sentence moved to
  `docs/REFERENCE-IMPLEMENTATION.md`. A Documentation section links both.
- The top-level README is shorter: its "Use cases" section moved, as written,
  to the new `docs/USE-CASES.md`, linked from the Documentation section.

### Fixed

- `extensions/org.opena2a/check.py` reports an attribute without an id as a
  FAIL line instead of crashing, and rejects duplicate attribute keys in the
  example span instead of keeping the last one. (#4)
- README "Note on naming" and the `docs/REFERENCE-IMPLEMENTATION.md` naming
  note no longer say the AIM backend emits only the pre-scoping `agent.*`
  names; they state that it dual-emits the scoped `gen_ai.agent.*` attributes
  alongside them. (#7)
- `examples/langchain.py` links to this repository under its current
  organization, `opena2a-standards`; `examples/test_links.py` keeps the
  examples from linking the old organization URL. (#8)
- The top-level README names the technique taxonomy "AI Agent Threat Matrix",
  the name `extensions/org.opena2a/registry.yaml` and its README use. (#9)
- The note on `gen_ai.agent.public_key.algorithm` and `docs/USE-CASES.md` name
  the registries that hold its identifiers (set up by RFC 9421 section 6.2 and
  RFC 7518 section 7.1) in place of RFC 7517 section 4.1, the `kty` parameter,
  and say the Falcon and SLH-DSA names are in neither;
  `examples/test_citations.py` keeps that citation out. (#15)

## 2026-06-15 — gen_ai.agent.* namespace sync

### Changed

- Registry definitions, README, and examples aligned with upstream PR
  [semantic-conventions-genai#291](https://github.com/open-telemetry/semantic-conventions-genai/pull/291):
  agent attributes scoped under `gen_ai.agent.*`; trust/drift/scan split into
  `.score`/`.verdict` plus opaque producer-scoped `.method` token pairs;
  fail-closed verifier note added on `public_key.algorithm`. (#1)
- `fga.*` left unscoped pending the working-group namespace decision
  ([#180](https://github.com/open-telemetry/semantic-conventions-genai/issues/180)). (#1)
- `docs/REFERENCE-IMPLEMENTATION.md` keeps the pre-scoping names the AIM
  backend emits today, with a migration note: the proposal is intentionally
  ahead of the live emitter until AIM's emitter update lands. (#1)

## 2026-05-20 — Initial proposal

### Added

- Initial semantic-conventions proposal for AI agent authorization
  observability: attribute definitions in `registry/agent.yaml` and
  `registry/fga.yaml`, README rationale, and
  `docs/REFERENCE-IMPLEMENTATION.md` documenting the AIM backend as the
  reference producer.
- `examples/langchain.py`: LangChain-to-OTel bridge emitting the nine
  `agent.*` and `fga.*` attributes.
- `examples/minimal_langchain_agent.py`: minimal LangChain agent used as the
  reference implementation for the Observability Summit talk.
- `gen_ai.agent.scan.verdict` framing clarified as producer-emitted; HMA
  integration flagged as roadmap, not shipped.
