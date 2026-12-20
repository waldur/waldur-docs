---
mentions:
  - feature:marketplace.show_call_management_functionality
---

# Data export

Waldur provides multiple ways to export data from the platform. This guide covers the export capabilities available for call management. For dashboards and the **Reports** page, see [Dashboards and reports](dashboards-and-reports.md).

![Export dialog with the Visible columns and Full report choices](../img/cm-export-dialog.png)

## Table export

Every data table in Waldur supports direct export to multiple formats.

### Available formats

| Format | Description | Use Case |
|---|---|---|
| **CSV** | Comma-separated values | Data analysis in Excel, Google Sheets, or scripts |
| **Excel** | Microsoft Excel format | Formatted spreadsheets with styling |
| **PDF** | Portable document format | Reports and printable documents |
| **JSON** | Structured data | Scripts and other tools |
| **Copy to clipboard** | Copy to clipboard | Quick paste into other applications |

### How to export

1. Navigate to any data table (proposals list, users list, reviews, etc.)
2. Click the **Export** button in the table toolbar
3. In the **Export as** dialog, choose:
    - **Format**: Copy to clipboard, CSV, PDF, Excel or JSON
    - **All pages**: Export all records or only the current page
4. Click **Export** to download the file

The export always covers what the table shows: its active filters apply, and
only the visible columns are written.

!!! tip
    Apply table filters before exporting to narrow down the data.

### Full proposal and review reports { data-requires="feature:marketplace.show_call_management_functionality !feature:marketplace.call_only" }

On a call's **Manage** page, the **Proposals** and **Reviews** tables offer a
second kind of export to call managers, call organisers and staff: under
**Content**, choose **Full report** instead of **Visible columns**. The server
writes it as a CSV of every page, with the table's filters applied:

- **Proposals** — one row per proposal: identity, created and submitted dates,
  applicant and organisation, state and current step, the primary science
  sub-domain and every science field with its share (for example
  `Astrophysics 60%; Plasma physics 40%`), requested duration, **one column
  per requested offering component** with the amount asked for, the review counts, average score and individual scores, and
  a column per scoring criterion.
- **Reviews** — one row per review: the proposal, round, step, reviewer,
  state, score (and criterion scores), public comment and review deadline.

Reviewers' private notes are never exported, and text that would start a
spreadsheet formula is written with a leading apostrophe.

#### Resource requests sheet

When an offering of the call asks
[its own questions on each resource request](checklists-and-forms.md#request-questions-per-offering),
the proposals export as an Excel workbook has a second sheet, **Resource
requests**, with one row per request of the exported proposals: **Proposal
ID**, **Proposal name**, **Round**, **Offering**, **Plan**, **Limits** (each
requested amount, such as `CPU hours: 1000 h; Storage: 10 TB`), then one
column per question. A question's column is headed by its
[export alias](checklists-and-forms.md#export-aliases-and-answers-from-the-profile),
or else its text; when the call's offerings use more than one form, the form's
name comes first. **Full report** in the portal downloads a CSV, which has no
second sheet, so ask the API for the workbook:

```bash
curl -H "Authorization: Token YOUR_TOKEN" -o proposals.xlsx \
  "https://waldur.example.com/api/proposal-protected-calls/CALL_UUID/export-proposals/?file_format=xlsx"
```

The CSV, and the workbook of a call whose offerings ask nothing, are
unchanged.

### Panel evaluation sheets { data-requires="feature:marketplace.show_call_management_functionality !feature:marketplace.call_only" }

Panels meet with a spreadsheet of their proposals' evaluations. Most of an
evaluation is not a review. Individual and consolidated reports, panel
comments and technical assessments are **step contributions** and the answers
to their steps' forms. Two exports cover them, each as CSV or Excel:

- **Panel sheet**: one row per proposal routed to the panel. Each row has the
  proposal and applicant, its current step, the amount requested per offering
  component, the review counts and scores with an average per criterion, the
  outcome of each assessment and decision step (or its status while it has
  none), and the technical assessment of each requested offering, with its
  conditions.
- **Evaluations**: one row per contribution to a step. Each row has the
  proposal, panel, step, offering (for a per-offering assessment),
  contributor, status, submission date, outcome, conditions and comment, then
  one column per question of the step's form with the answer given.

Where to download them:

- **Call edit page → Evaluation workflow → Panels**: each panel's actions
  menu offers **Panel sheet (Excel)**, **Panel sheet (CSV)**,
  **Evaluations (Excel)** and **Evaluations (CSV)** for that panel.
  **All panel sheets (Excel)** downloads one workbook with a sheet per panel.
- **Manage → Reviews**: the **Evaluations** menu exports every contribution
  of the call, narrowed by the list's round and proposal filters.
- **My reviews → Calls**, for panel members: the **My panels** table lists
  the panels you chair or sit on, with the same four downloads for each.

Who can download them:

- **Call managers, call organisers, staff and support**: any panel's sheet
  and the whole call's evaluations.
- **A panel's chair and members**: their own panel only. Asking for another
  panel is refused.

What a panel's chair or member gets in the file is no more than the proposal
pages show them:

- **Contributions**: only those they may read, such as their own and the
  outputs of earlier steps their step reads.
- **Blind steps**: contributor names are hidden behind an anonymous label
  (*Contributor 1*, *Reviewer 1*), as on the proposal.
- **Review scores**: only those they can read on screen, such as the score of
  their own review.
- **Step outcomes**: only those the proposal's step list shows them. An
  allocation decision held until the round's results are published shows as
  *Active*.
- **Applicant details**: follow the call's applicant visibility settings.

A proposal the reader has a pending or recused conflict of interest with is
left out of their file, and so is a proposal whose applicant team they are on.
The second rule applies to call managers and organisers too.

The same `panel_uuid` (one panel) and `call_step_uuid` (one workflow step)
filters are also accepted by the proposal and review exports, for API use.

### One proposal as a PDF { data-requires="!feature:marketplace.call_only" }

**Download PDF** on a proposal (on the proposal page, or in a proposal row's
actions) renders the proposal as one document, for archiving or a panel
meeting. Waldur builds it on the server, from what the person downloading it
may read, so each reader gets their own version:

- **Everyone who can open the proposal** gets the application as the applicant
  filled it: fields, summary and description, requested resources with the
  answers to each request's questions, team and the names of its attachments. Applicant details follow the call's applicant
  visibility settings, and an offering's provider sees only their own
  offerings' requests.
- **The call team** (call managers, call organisers, staff and support) also
  gets the evaluation record: each workflow step with its status, outcome,
  reasons, dates, internal notes and, unless the step is blind or its
  decision is held, who completed it; the contributions;
  the technical assessment per offering; released reports; the round's
  ranking, final score and recommendation; and the award.
- **The applicant team** sees an evaluation step's outcome and reports once
  they are released to them, and the award once the decision is released. They
  never see internal notes, reviewers' private comments or the ranking.
- **Evaluators** (reviewers, rapporteurs, panel members) get what they can read
  on the proposal page, and no more.

The attachments themselves are not included.

The round's ranking has its own export and import — see
[Ranking and meeting notes](round-rankings.md#ranking-and-meeting-notes).

## Call reports { data-requires="feature:marketplace.show_call_management_functionality !feature:marketplace.call_only" }

The **Reports** page (Portfolio, Workflow, Reviewers, Rounds and Budgets) is described in
[Dashboards and reports](dashboards-and-reports.md#call-reports).

## Saved filters

Table filters can be saved for reuse:

1. Configure your desired filters on any data table
2. Click the **Save filter** button
3. Enter a name for the saved filter
4. The saved filter appears in the filter dropdown for quick access

## Management command export

For administrators, Waldur provides management commands for comprehensive data export:

```bash
# Export full platform structure to JSON
waldur export_structure --output backup.json --verbose

# Export with event history
waldur export_structure --output full_backup.json --include-events
```

The structure export includes:

- Users and permissions
- Organizations and projects
- Marketplace data (categories, offering groups, offerings with their screenshots and files,
  plans, resources, orders)
- Billing information (invoices, credits, usage, payment profiles and payments)
- Checklists and answers
- Calls for proposals (call-managing organisations, calls with their documents and offerings,
  rounds, resource pools, proposals with their documentation and their requested and awarded
  resources, reviews, reviewer assignment batches, step contributions, reviewer suggestions and
  project role mappings)
- Feedback (collectors and who they ask, and feedback reports)
- The uploaded files these records point at (see below)

Among what it leaves out are feedback surveys, support requests and their attachments.

### Uploaded files

Waldur keeps every uploaded file in its database: logos and images, documents, proofs of payment,
screenshots, files in checklist answers and images in descriptions. The export writes the files
its records point at into a folder next to the JSON file, and lists them in the JSON:

```bash
# Writes backup.json and the folder backup.media/
waldur export_structure --output backup.json

# Choose the folder
waldur export_structure --output backup.json --media-dir /secure/backup-files

# Records only: file names are kept, file content is not written
waldur export_structure --output backup.json --no-media
```

The folder holds one file per distinct content, named by its SHA-256 checksum, so a file
attached in several places is written once. Files nothing points at are left out.

The folder holds private documents such as CVs and proofs of payment. The export creates the
folder and its files readable by their owner only. Keep it, and the JSON file, as private as the database itself: the
JSON file also holds feedback notes, payment details and authentication tokens.

### Moving a portal to another installation

Export from the source, then clean and import on the target. `cleanup_structure` deletes the
target's organizations, projects, users, marketplace, billing and proposal data, and its uploaded
files, without asking for confirmation: run it only on an installation you mean to replace.

```bash
waldur export_structure --output backup.json
# on the target
waldur cleanup_structure --dry-run   # what would be deleted
waldur cleanup_structure
waldur import_structure --input backup.json   # reads backup.media/; or pass --media-dir
```

The import stores each file exactly as exported, with the same identifier, name and content, so
links to it keep working. It never changes a file. It refuses, and reports, a file that:

- has a different checksum or size from the one in the export
- has content of a different type from the one in the export
- is an SVG image containing a script (Waldur removes scripts from SVG uploads, so such a file
  was changed outside Waldur)
- is stored on the target under the same name but a different identifier, for example a file
  uploaded there with the same original file name

A record is linked only to a file the import stored, or found already stored, as the export
describes it. A record whose file was refused, or not exported (`--no-media`), is imported
without the file, and the import reports the reference as
`No file from the export for reference <name>`. A file already on the target with other content
is kept unless `--update` is given.

`cleanup_structure` also deletes the saved version history of the records it deletes, and every
uploaded file that no remaining record, saved version or setting points at. Files of records it
keeps (for example users under `--skip-users`) and the portal's logos stay. Pass `--skip-media`
to keep all uploaded files. A dry run counts only the history and files that nothing points at
already: it deletes no records, so it cannot tell what the cleanup would leave behind.

## API-based export

All data accessible through the Waldur REST API can be exported programmatically:

```bash
# Export proposals for a specific call
curl -H "Authorization: Token YOUR_TOKEN" \
  "https://waldur.example.com/api/proposal-proposals/?call_uuid=CALL_UUID&page_size=1000"
```

See the Integrator Guide for API documentation.
