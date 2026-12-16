# How we work { #so-arbeiten-wir }

Ablago is made in the open and with AI support, but not on the pattern "AI, just do it". A person sets the idea and the goal, Claude (an AI by Anthropic) delivers code and drafts, tools and a separate review pass look for mistakes, and in the end the person checks whether the result fits the idea. People from outside regularly tell us where we are wrong.

![Cycle of a change: idea and goal, code and draft, automatic checks, review from fixed perspectives, try out and decide, release, feedback from outside, next idea](../../mitmachen/grafiken/so-arbeiten-wir.svg){ .grafik }

*The graphic is in German.*

## Why with AI { #warum-ki }

Ablago is to a large part programmed with AI. That is a deliberate choice, and we say so openly.

- **The AI builds what a person thought up.** What Ablago should do, how a family orders its paperwork and when a notice period really counts is process and domain knowledge. It lives in the person who designs Ablago. An AI can only render what was put in.
- **The maintainer is a trained software developer.** He understands what the AI writes, reads the changes and decides. With AI it is much faster, not different.
- **Checks come from outside, not from gut feeling.** Every change runs through linters, strict type checking, tests, CodeQL and further [tools](#werkzeuge). The [OpenSSF Scorecard](https://scorecard.dev/viewer/?uri=github.com/motom001/dms) rates in public how the project handles security, and the [test bench](#pruefstand) measures every week with made-up documents how well Ablago recognises mail.
- **The code is documented and meant to stay readable.** Every domain folder has a README, size limits keep files and functions small, and the [developer manual](https://help.ablago.app/entwickler/aktuell/) describes the structure (in German).

You develop software yourself? Then we are especially interested in **how fast you find your way in the code**. Tell us in the [discussions](https://github.com/motom001/dms/discussions) or in an issue, even if the answer is "not at all".

## 1 · Who does what { #aufgabenteilung }

| Who | Task |
|---|---|
| **Maintainer** (person) | Sets ideas and goals, sets priorities, decides design questions. Tries results in the running application and checks whether they are understandable for Lena, one of our [personas](../personas/README.md). |
| **Claude** (AI) | Writes code, tests, manual texts and pictures for these ideas, opens issues and pull requests, evaluates measurements and makes proposals, usually as a choice A/B/C. The maintainer picks. |
| **Tools** | Check every change automatically before it may enter the main branch (see [tools](#werkzeuge)). |
| **People from outside** | Try Ablago, read the code and say what bothers them (see [feedback from outside](#von-aussen)). |

That Claude takes part is visible on purpose: commits carry `Co-Authored-By: Claude`, comments in pull requests are marked as worked out with Claude.

??? info "What the AI does not decide alone"
    - **What gets built.** Without an issue and a goal from the maintainer, no new functionality is created.
    - **Design and principles.** The [principles of the interface](../grundsaetze/grundsaetze.md) and the [pattern catalogue](../grundsaetze/musterkatalog.md) are only changed together with the maintainer.
    - **Approvals.** An issue is approved when it moves from status *Draft* to *Backlog*. Only collaborators of the repositories may do that; a pull request for an issue in *Draft* goes back to draft automatically ([Where an issue stands](https://github.com/motom001/dms/blob/main/CONTRIBUTING.en.md#where-an-issue-stands)).
    - **Making vulnerabilities public.** Findings are first fixed internally and then published with a neutral title ([security policy](https://github.com/motom001/dms/security/policy)).
    - **Real documents.** No real document goes into a repository. Tests use [made-up demo data](https://help.ablago.app/demodaten/).

## 2 · Review from fixed perspectives { #sichten }

Every change is looked at from these perspectives. Others, such as accessibility or performance, are added when needed.

| Perspective | Asks |
|---|---|
| **Development** | Is it built cleanly, tested, does it fit the structure? |
| **Clients and packages** | Do apps, Home Assistant, the Python client and packages in the catalogue keep working? |
| **Quality** | Does Lena understand it? Are manual, tips and texts right? Does it keep to the principles? |
| **Security** | Can someone reach other people's documents, rights or data? What happens with malicious input? |

**Four-eyes principle:** whoever built a change never reviews it themselves. If a pull request needs a second look, it carries the label `prüfen: Qualität` or `prüfen: Sicherheit`. A separate review pass that did not build the change writes its result as a comment into the pull request. Only then is it merged. Whether a review is needed is settled before the work begins.

??? info "Typical reasons for a review"
    - `prüfen: Sicherheit` (security): sign-in, rights, sharing, interfaces, new dependencies, everything that reads foreign files (PDF, email, Office), workflows with write permissions.
    - `prüfen: Qualität` (quality): visible changes to the interface, new flows, larger rework of the manual.
    - Plain text fixes, dependency updates from Dependabot and measurement reports usually need no second look; green CI is enough for them.
    - Once a pull request with a label is merged, the review comment stays in it. So it remains traceable later who reviewed what.

## 3 · Tools { #werkzeuge }

No pull request enters the main branch while the required checks are not green. On top of that, runs check the whole weekly or before every release. Everything runs openly in GitHub Actions; anyone can look at the runs and logs.

| On every pull request | Weekly or before the release |
|---|---|
| Static analysis: strict TypeScript, OXLint, Prettier, dependency rules, dead code | Fuzz tests (PDF, recognition) with a changing seed |
| Tests of server, interface and shared code, with PostgreSQL | Web scanner (OWASP ZAP) against a freshly started Ablago |
| Smoke tests through the whole application | Security check of the shipped images |
| Install all packages from the catalogue with this state | Load test, interface measurements, tests with a shifted clock |
| Build the image and install it on trial | Test bench for recognition with the demo data |
| CodeQL, check of new dependencies for vulnerabilities and licences | Licences, test coverage, OpenSSF Scorecard |

<span id="statische-analyse"></span>
??? info "Static analysis in detail"
    - **TypeScript** in strict mode (`strict`), with TypeScript 7.
    - **OXLint** with the rules of typescript-eslint (also with type information), plus own rules such as "do not swallow errors". Size limits for files and functions keep the code in readable pieces. Known legacy issues are kept in an inventory that may only shrink.
    - **Prettier** for consistent formatting.
    - **dependency-cruiser** checks which domain folder may use which other one.
    - **knip** finds dead code and unused dependencies.
    - **Own style rules**: no fixed colours in the interface, CSS classes only with their owner, every domain folder with a README.
    - **CodeQL** for TypeScript, JavaScript and the workflows themselves (in dms, dms-registry, dms-clients and dms-appstore).
    - **shellcheck** for the scripts in the image.
    - The same runs locally: `npm run pruefen` (fast rules in one minute), `npm run lint`, `npm run typecheck`. How is described in the developer manual under [Stil und Abhängigkeiten](https://help.ablago.app/entwickler/aktuell/stil/) (in German).

<span id="tests"></span>
??? info "Tests"
    - **Server tests** against two PostgreSQL versions (18 and 19), split into three parallel parts, with a real IMAP test server for fetching mail.
    - **Smoke tests** operate the whole application from outside, in one and in two processes.
    - **Tests with a shifted clock**: end of month, 29 February, turn of the year, daylight saving time. Calendar bugs show up before a real last day of the month arrives.
    - **Fuzz tests** feed PDF processing and recognition with randomly altered input. Short in every pull request, long on Mondays.
    - **Test coverage** is measured weekly. It shows where tests are missing and never turns a run red.
    - **Load test** in steps from 5,000 to 1 million folders. The small and medium steps are a promise: if they get slower, the run turns red.
    - **Interface measurements**: the most frequent flows are operated in the browser, also with a throttled processor. If a step gets noticeably slower, the run turns red.
    - **Clients**: the Home Assistant client runs with full test coverage against a real Ablago, the Python client is compared daily with the interface of the newest stable release.
    - **Packages**: every package in the catalogue is built, tested and checked with Ablago's installer in its pull request in dms-registry, and in turn every change to Ablago is checked with all packages.

<span id="sicherheit"></span>
??? info "Security and supply chain"
    - **Web scanner (OWASP ZAP)** before every release: a fresh Ablago from the image just built is crawled while signed in as an administrator. If anything from "medium" upwards remains, the release is held back.
    - **Trivy** checks every image when it is built. The **security check** additionally checks the shipped images `:latest` and `:stabil` regularly with a second database (Grype) and matches core parts such as poppler, qpdf, Node.js and PostgreSQL directly against reported vulnerabilities.
    - **Dependencies**: Dependabot proposes updates weekly. New dependencies are checked in the pull request for known vulnerabilities and licences and must be justified. Once a quarter a risk profile of all parts is written.
    - **Supply chain**: workflows run with as few permissions as possible, third-party actions are pinned to fixed versions. Every image gets a bill of materials (SBOM) and a provenance attestation that can be verified with `gh attestation verify`.
    - **OpenSSF Scorecard** rates in public how the project handles security: [result on scorecard.dev](https://scorecard.dev/viewer/?uri=github.com/motom001/dms).
    - **Licences**: every licence in the image must be on an allow list; every release lists all parts with their licence.

<span id="pruefstand"></span>
??? info "Test bench: measuring recognition with demo data"
    Whether Ablago recognises mail correctly is not measured by feel, but with the [demo set](https://help.ablago.app/demodaten/): about 580 made-up documents from the lives of the personas, each with the right answer.

    - The **test bench** starts a fresh Ablago from the newest image every week, files all documents and compares the result with the answers: document type, sender, target folder and fields, also per persona.
    - The **reports are public** under [demodaten/berichte](https://github.com/motom001/dms-grundlagen/tree/main/demodaten/berichte). Two runs on the same state give the same result; so every improvement can be measured again.
    - In the **blind test**, an AI sorts all documents without knowing the answers. That shows what would be achievable ([evaluation](https://help.ablago.app/demodaten/blindversuch/auswertung/), in German).
    - The **XRechnung e-invoices** in the set are validated with the official validator of KoSIT.
    - The rule: first understand and reproduce the cause of a mistake, then change something. No new setting as a way out.

## 4 · Feedback from outside { #von-aussen }

Tools find bugs in the code. Whether Ablago is understandable and whether the code is good, people tell us. That is why we regularly get a look from outside, a kind of audit.

| Who | What came out of it |
|---|---|
| **Test persons who match the personas**, such as a beginner without an IT background | Pictures that show how things connect help more than good text. This led to the flow pictures and summaries in the manual ([So schreiben wir Handbücher](https://help.ablago.app/grundsaetze/handbuecher-schreiben/), in German). |
| **Experts from document management**, accompanied during their first try | Their first impression is written down and turned into issues at the end: [First impression](erster-eindruck.md). |
| **Software developers** who look through the source code | Stricter lint rules with size limits, large files split into smaller domain folders. |
| **Everyone who writes an issue** | [Issues richtig anlegen](https://help.ablago.app/mitmachen/issues/) (in German) |

We do not name test persons. Their feedback goes into the repositories as an issue with its target group (persona).

## 5 · From merge to release { #release }

1. **Every merge** builds the image `:main`. It is meant for testing, not for daily use.
2. **Every Tuesday** a release with the tag `:latest` is made from `main`; the web scanner runs before it.
3. **After 72 hours** without a serious bug it moves up to `:stabil`. We recommend this tag for daily use.
4. **Security release**: if it is urgent, there is a release out of turn.

Details are in the developer manual under [Release](https://help.ablago.app/entwickler/aktuell/release/), the severity of bugs under [Issues richtig anlegen](https://help.ablago.app/mitmachen/issues/#was-danach-passiert) (both in German).
