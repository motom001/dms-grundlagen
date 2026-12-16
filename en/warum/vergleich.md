# Ablago and a classic document manager { #vergleich }

A classic document manager puts the **document** at the centre: every scan gets tags, a correspondent and a type, and search finds it again. Ablago puts the **thing** at the centre that the paperwork is about: the contract, the car, the heating system. Documents hang on that record ("Mappe"), and records link to each other.

Both make sense. If you mainly want to get rid of paper and find it again, a classic document manager serves you well. If you want to keep track of deadlines, connections and a family with their own accounts, Ablago is built for that.

!!! info "How this page is meant"
    The column "Classic document manager" describes what such programs typically offer, not one particular product. Many can do more with add-ons. If something is missing or no longer true, tell us in the [discussions](https://github.com/motom001/dms/discussions).

## At a glance { #auf-einen-blick }

| | Classic document manager | Ablago |
|---|---|---|
| **At the centre** | the document with tags | the record (contract, car, appliance) that documents hang on |
| **Order** | tags, correspondent, document type, storage path | record types with their own fields, tabs and links |
| **Deadlines** | mostly via fields or add-ons | built in: notice periods, warranties, reminders, calendar |
| **For whom** | one person or a small team | a family or a small business, everyone with their own account and permissions |
| **Running it** | self-hosted, Docker | self-hosted: Docker, NAS app stores, Windows, Raspberry Pi |
| **Licence** | often copyleft (GPL, AGPL) | Apache-2.0, permissive ([what that means](#lizenz)) |

## Capturing paperwork { #erfassen }

| Feature | Classic document manager | Ablago |
|---|---|---|
| Upload in the browser | yes | yes |
| Inbox folder for the scanner | yes | yes |
| Fetching from an e-mail mailbox | yes | yes, several mailboxes too |
| Taking photos with the phone | mostly via a separate app | in the browser, no app needed |
| Dragging mails from Outlook into the window | rarely | yes |
| Splitting a batch scan into single letters | often with separator sheets | yes, with separator sheet or by hand |
| Text recognition (OCR) | yes | yes, as a package in many languages |
| Reading e-invoices (XRechnung, ZUGFeRD) | rarely | yes |

## Organising { #ordnen }

| Feature | Classic document manager | Ablago |
|---|---|---|
| What a document is | tags, correspondent, type | a record of a record type (contract, invoice, vehicle …) |
| Custom fields | yes, per document | yes, per record type, with required fields and checks |
| Connections | via shared tags | records link to each other: from the heating system to the maintenance contract to every invoice |
| Ready-made templates | rarely | packages from the catalogue: household, house, vehicles, letting, authorities … |
| Suggestions when filing | yes, often learning | yes: record type, target record and values such as amount and date |
| Several versions of a document | rarely | yes, earlier versions are kept |

## Finding again { #wiederfinden }

| Feature | Classic document manager | Ablago |
|---|---|---|
| Full-text search, scans included | yes | yes |
| Saved views and filters | yes | yes, per record type, sortable and filterable |
| Similar documents | partly | yes |
| Filing as a drive on your computer | rarely | yes |

## Deadlines and tasks { #fristen }

| Feature | Classic document manager | Ablago |
|---|---|---|
| Notice periods and warranties | via custom fields or add-ons | built in, with "To do" |
| Reminders on a record | rarely | yes, with a daily summary |
| Calendar by month and year | rarely | yes |
| Assigning tasks to others | rarely | yes, with a stand-in during absence |
| Automations | yes, rules on arrival | yes, rules on arrival and on a schedule |

## Using it together { #gemeinsam }

| Feature | Classic document manager | Ablago |
|---|---|---|
| Several accounts | yes | yes |
| Permissions | per document, person or group | per record type and view, with rules and a test run |
| Notes and mentions | notes | notes, mentions and history |
| Sharing via link | yes | yes |

## Security and your own data { #sicherheit }

| Feature | Classic document manager | Ablago |
|---|---|---|
| Runs at your place | yes | yes |
| No telemetry | mostly | yes, no connection to the internet on its own |
| Two-factor sign-in | partly | yes, passkeys too |
| Backup | mostly set up by yourself | built in: encrypted, scheduled, with test restore and emergency sheet |
| Passwords in your paperwork | no | encrypted in the record |
| Export in open formats | yes | yes, for every person and as a full export |

## For the self-employed and small businesses { #betrieb }

| Feature | Classic document manager | Ablago |
|---|---|---|
| Archive mode with deletion lock | rarely | yes |
| Template for the procedural documentation | no | yes |
| Data subject access request (Art. 15 GDPR) | no | yes, as a ZIP with cover sheet |
| Sign-in via a provider (OpenID Connect) | partly | yes |

## Licence: what you may do with the code { #lizenz }

Ablago is licensed under **Apache-2.0**. Many classic document managers use a **copyleft licence** such as GPL-3.0 or AGPL-3.0. For use at home this makes no difference: both are free of charge, and you may use them freely. It matters when you pass the code on, build it into your own product or run Ablago for others.

| Kind of licence | Examples | What it allows | What it requires |
|---|---|---|---|
| **Permissive** | Apache-2.0, MIT | use, change, pass on, also in your own and in sold products | keep the licence and copyright notices; your own code may stay closed. Apache-2.0 also covers patents explicitly. |
| **Copyleft** | GPL-3.0, AGPL-3.0 | use, change, pass on | whoever passes it on must publish changes and programs built on it under the same licence; with the AGPL this already applies when you offer the program to others as a service over the network. |
| **Source available** (not open) | various | read the code | use, changes or passing it on are restricted, for example to private use or against a licence fee. |

We chose Apache-2.0 on purpose: a service provider who sets up Ablago for customers, a business that connects it to its own programs, or someone who sells a package should be able to do so without legal hurdles. The name and logo of Ablago are not covered by the licence. This is not legal advice; the text of each licence applies.

## Where a classic document manager is ahead { #wo-klassisch-vorn }

To be honest: Ablago is young. The well-known classic document managers have been around for years, with a large community, many guides, third-party apps and add-ons. If you only want to scan paper and find it again, you get there quickly. Ablago pays off as soon as connections, deadlines and several people come in.

Whether Ablago suits you is shown by the [5-minute test](wofuer.md#der-5-minuten-test). What Ablago can do in detail is on [What Ablago can do](kann.md).
