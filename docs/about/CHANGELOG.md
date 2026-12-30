# Changelog

## 8.1.5-rc.18 - 2026-12-30

### Highlights

OpenStack providers can now bill GPUs by usage, based on the flavor of each virtual machine. Chat notifications reach users through their operating system even when Waldur is closed. Call managers can edit notification rules directly in the Call designer and set richer rules on form questions, while providers can fill in and approve their contributions without leaving the provider call desk.

### What's New

- **GPU billing for OpenStack**: Providers can turn on "Bill GPUs by flavor" in an offering's billing settings to charge for GPUs based on usage, with GPU price notices shown when deploying a virtual machine.
- **Notifications while Waldur is closed**: Chat notifications can now be pushed to the operating system when Waldur is not open in the browser.
- **Notification rules in the Call designer**: Call managers can edit a call's notification rules in the Call designer, and a call's other emails can be previewed by the event that triggers them.
- **Smarter form questions**: Call form questions can be made required depending on another answer, limited in text length, or restricted to whole numbers. The Call designer preview lets you try the answer that makes a question required.
- **Custom labels in calls**: A call can set its own labels for the Project details fields and for its panel.
- **Contributions in the provider call desk**: Providers can fill in the form and approve contributions in the call desk, with the same table, statuses, details and actions as in the portal.

### Improvements

- **Consistent proposal information**: Proposal states, durations, science fields and labels now match across the portal, Expert workspace and provider call desk. The call desk also shows the same workflow tracker as the portal.
- **Form answers**: Answers are shown in full, limited to the questions whose conditions apply, and appear the same way in the Expert workspace as in the portal.
- **Expert profiles**: Expertise and publications are now managed through the same lists and dialogs in the portal and the Expert workspace.
- **Clearer workflow decisions**: The reject and complete step dialogs now state that a rejection or negative outcome stops the proposal rather than sending it back a step.
- **Step notification rules**: The rules table now shows which proposal roles are notified.
- **OpenPortal usage reports**: Usage is now shown in the unit of its report, including for reports stored before units were introduced. This comes with a move to OpenPortal 0.95.
- **Provider approval checks**: Required options and comparison rules are now checked when a provider approves an options change.
- **Faster loading**: AI assistant components and shared package code are now loaded only when needed.
- **Interface polish**: Rancher template forms and Arrow link tables have a cleaner layout, micro-apps have consistent empty states, loading spinners and focus outlines, and offering cards without an image no longer show the Waldur logo.
- **Smaller refinements**: The end date request dialog shows the accepted date format, the loading screen is branded from the first visit, and Call template has moved to the Templates section of the Call designer.
- **Site agent plugins**: The plugin catalogue has been refreshed for the Kubernetes custom resource plugin.

### Bug Fixes

- Text typed into a workflow step's form is no longer lost while its answers are being saved.
- Optional questions with repeated rows can now be left empty.
- Locked fields no longer block applicants from submitting requested changes to a proposal.
- Opening a plan's description or price calculator no longer closes the form underneath.
- Prices of prepaid components are now hidden when prices are set to be hidden.
- HTML text options are now displayed instead of causing a crash.
- Removing selected affiliations from the reviewer profile now works.
- Push notification endpoints are kept out of Sentry breadcrumbs, the deployment title is now escaped in the page HTML, and the `tar` and `minimatch` dependencies have been updated to versions without known vulnerabilities.
- Secrets for the UVK Everypay sidecar and related pod scheduling have been fixed in the Helm chart.

### Core Component Activity

- **Waldur Mastermind**: [9 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.5-rc.17...8.1.5-rc.18) - usage-based GPU billing, OS push notifications, call labels and email previews, OpenPortal report units
- **Waldur Homeport**: [73 commits](https://github.com/waldur/waldur-homeport/compare/8.1.5-rc.17...8.1.5-rc.18) - Call designer notification rules, form question rules, provider call desk contributions, components shared between the portal and micro-apps
- **Waldur Helm**: [1 commit](https://github.com/waldur/waldur-helm/compare/8.1.5-rc.17...8.1.5-rc.18) - UVK Everypay sidecar secrets and pod scheduling fix

---

## 8.1.5-rc.17 - 2026-12-29

### Highlights

This release gives call managers much finer control over how proposals are evaluated. Proposals can follow different evaluation tracks, with priority tracks ranked first, resubmissions link back to the earlier proposal, and experts can approve or return each other's reports. The Call designer gains Schedule and Call template pages, and project teams can now see paused resources and cost policies directly in their project. Operators get a fuller audit trail for roles and service accounts, along with many fixes across OpenStack, AWS, OpenPortal and helpdesk integrations.

### What's New

- **Evaluation tracks**: Proposals can be sent down different evaluation tracks chosen at the administrative check, and the track can be changed later from the proposal or the proposals list. Tracks can carry a priority that puts their proposals first in ranking and allocation.
- **Resubmissions**: Applicants can link a resubmission to its earlier proposal, and experts can start their report from the earlier one.
- **Report approval**: Other experts can approve a report or return it, and a step can be completed with a stated reason.
- **Multiple assessments per offering**: Offering teams can add further assessments, and the person completing the step picks which one to use.
- **Call email controls**: Call managers can switch a call's proposal emails on or off, and choose who is informed about the conditions of an award.
- **Single proposal manager**: A call can require exactly one manager per proposal. Granting the role hands the proposal over, with a warning beforehand and a notification to the previous applicant.
- **One request per offering**: A call can limit each proposal to a single resource request per offering.
- **Conflict-of-interest declaration**: Reviewers declare that they have no conflict of interest when they accept an assignment.
- **Call designer pages**: New Schedule and Call template pages cover round planning, step durations and applying or saving templates.
- **Provider call desk**: Providers can list what they deliver for awards and filter resources by award, call and end date.
- **Reviewer management**: Call managers can import reviewer assignments from a CSV file, message the reviewers of selected proposals, and open the response to reviews for several proposals at once.
- **Metric packs**: A set of catalogue metrics can be adopted in one step.

### Improvements

- **Project overview**: Paused resources and cost policies are shown inside the project, and usage policies are named on paused or downscaled resources.
- **Project search**: Projects can be searched by team member, role, description and staff notes, and lists show member counts.
- **Call settings**: Call managers can edit the project description template and set a minimum number of supporting documents.
- **Proposal editing**: Applicants can add resource requests while a change request unlocks resources, move a request to another offering, and clear a form answer for the whole team.
- **Proposal invitations**: Call managers can resend and cancel proposal invitations.
- **Review process**: Panel chairs can assign evaluators and complete their step, summed scores and passing lines are shown, submitted work can be reopened, and reviewers can give a reason when sending back a review.
- **Clearer workflow guidance**: The current step card names the next step, and users are told in advance when a step cannot be completed or why a mail preview or dry run is refused.
- **Audit trail**: Role changes made by deployments, service account changes and API key rotations are now logged. Each role has a history view, and SAML2 logins and logouts appear among authentication events.
- **Adding resources**: The Add resource dialog lists the project's own tenants, and virtual machines can be created from a tenant's actions.
- **Site agents**: Administrators can follow the progress of resource syncs.
- **Offering changes**: Component renames now carry over to orders, resource projects, autoprovisioning rules and, when offerings are merged, calls.
- **Feedback reports**: The vendor's ticket ID can be recorded on a feedback report.
- **Structure import**: A structure file is imported as a whole or not at all, and can include password hashes and history.
- **Configuration**: Unused settings were removed, new setting values are validated, and Waldur warns about unknown keys in static settings. The broken `switching_backend_server` command was removed.
- **API validation**: Malformed request bodies and unexpected query parameter values are now refused with a clear error, which may affect clients that relied on them being ignored.
- **Helm and database maintenance**: Helm deployments can set the invoice issuer's country. The Docker Compose upgrade script now collects table statistics after a database upgrade, and the Helm guides describe the same step.

### Bug Fixes

- **Confidentiality**: Held decisions stay secret until a round's results are published, and cost policy figures are hidden from users who may not see a project's costs.
- **Roles and reviewers**: Roles are revoked when a call, round or proposal is deleted, and recused reviewers are no longer suggested as alternatives.
- **Policies**: Flags set by staff are no longer overridden, pauses are lifted even if the offering stops supporting pausing, and resources that a cost policy cannot restrict are reported.
- **Terms of service**: Placing an order no longer records consent to an offering's terms.
- **OpenStack**: Fixed snapshot synchronisation, lost tenant limit updates, limits of imported tenants, and failures on instance ports without a subnet.
- **AWS and DigitalOcean**: SSH keys with long names are accepted, AWS instances created with an SSH key keep their backend ID, and unrecognised DigitalOcean errors keep their text.
- **OpenPortal**: Update orders for allocations are processed, and the allocation actions in the admin work again.
- **Helpdesks**: Zammad, Jira and SMAX integrations handle a missing Waldur user.
- **Campaigns**: Discounts are limited to the available stock, and activating a campaign no longer trips over invoice items without a resource.
- **AI assistant**: The assistant no longer crashes on paused resources and explains more of the reasons for a pause.
- **Science domains**: Loading a preset no longer adds sub-domains under another preset's domains, and conflicts are shown.
- **Helm settings**: The invoice payment interval and the `invitation_disable_multiple_roles` feature now take effect.
- **Performance**: Reduced database queries for usage statistics, invoice totals, external networks and recommended amounts.

### Core Component Activity

- **Waldur Mastermind**: [114 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.5-rc.16...8.1.5-rc.17) - evaluation tracks, resubmissions, report approval, metric packs, audit logging, stricter API validation and provider fixes
- **Waldur Homeport**: [67 commits](https://github.com/waldur/waldur-homeport/compare/8.1.5-rc.16...8.1.5-rc.17) - call management screens, Call designer pages, provider call desk, project search and policy visibility
- **Waldur Helm**: [4 commits](https://github.com/waldur/waldur-helm/compare/8.1.5-rc.16...8.1.5-rc.17) - invoice and invitation settings fixes, PostgreSQL chart update and database maintenance guidance
- **Waldur Docker Compose**: [1 commit](https://github.com/waldur/waldur-docker-compose/compare/8.1.5-rc.16...8.1.5-rc.17) - table statistics collection after a database restore or upgrade

---

## 8.1.5-rc.16 - 2026-12-23

### Highlights

This release gives call managers much more control over how proposals are collected and evaluated. Workflow steps and evaluator roles can now be edited in the Call designer, forms can reuse answers from earlier steps, and submitted reviews can be reopened. Service providers can see resource usage from their own workspace, with a per-user filter that covers the whole usage history. Resource pages also explain more accurately why a resource is paused, and removed projects can no longer be edited by mistake.

### What's New

- **Call designer**: The Call forms app is now the Call designer, where call managers can also edit a call's workflow steps and manage its evaluator roles. An evaluator role that a step still names as contributor or hand-over target can no longer be deleted.
- **Answers from earlier steps**: A form can show questions based on what an earlier step answered, and fill in answers from it. A filled-in answer that someone clears and saves stays blank.
- **Confirmation questions**: A new question type is answered only by ticking a checkbox, for example to accept a statement in an application form.
- **Reopening submitted work**: A submitted review can be reopened for its reviewer, and a submitted contribution can be reopened even after its step is completed. Both are backend changes in this release.
- **Sum-based scoring and passing line**: The backend can now score a call as the sum of its criteria and mark proposals that fall below a passing line.
- **Call templates for existing calls**: The backend now supports applying a call template to a call that already exists.
- **Recommended amounts**: Hosting entities can enter the resource amounts they recommend, and these are shown with the proposal.
- **Additional assessments**: Additional assessments of an offering are kept and shown with their authors.
- **Offerings per round**: Call managers can choose which rounds an offering is available in, and applicants see only the offerings for their round.
- **Individual deadline extensions**: One evaluator's deadline can be extended directly from the proposal's contributions.
- **Ended evaluator assignments**: A proposal can show evaluator assignments that have ended, with the reason and the work done under each.
- **Christmas login page**: Operators can select a festive login page layout.

### Improvements

- **Copy or original form**: When picking a form for a call, managers can choose between using the original and making a copy.
- **Call checks**: Workflow checks now compare the decision date with each round's schedule, and the Scenarios and Changes validation tabs have a clearer layout.
- **AI for Science template**: Expert evaluation now runs alongside the technical assessment.
- **Allocation outcome**: Resources are listed by name, and orders awaiting the provider count as ordered.
- **Usage for providers**: The Usage tab and per-user filter are available on resources opened from the provider workspace.
- **Usage reporting**: Usage can now be reported for resources in the Erred state.
- **Staff re-authentication**: Staff who sign in through an identity provider can make guarded changes without re-authenticating, unless a new setting enforces it. The setting is available in the Helm chart and Docker Compose.
- **Site agent monitoring**: The progress of site agent resource syncs is reported per offering.
- **Role checks**: The role hygiene page flags project roles that can add people but cannot grant the member role.
- **Cookie choice**: Each person's analytics cookie choice is remembered on their account.
- **Notifications**: The notification list offers a way to redo what a removed email link did, and explains the "Not sent" status.
- **Expert workspace**: The Tasks and Profile pages are tidier, and the workspace is translated into Estonian and German.
- **Disaster recovery and capacity forecast**: Alerts, dialogs and tables have been made clearer and more consistent.
- **Faster lists**: Invoice, plan, call and other lists load related data once per page.
- **Upgrade summary**: Release candidate deployments now see only what is new since their previous version.

### Bug Fixes

- Resource pause records now correctly show when a SLURM policy lifted a restriction, name the grace period when it caused the pause, and survive attribute updates from a backend. Existing incorrect records are corrected during the upgrade.
- Removed projects can no longer be edited, and recovering an expired project now asks for a new end date.
- The user filter now applies to the whole usage history.
- Kubernetes cluster orders that use a customer's own VPC now store the correct tenant identifier.
- OpenPortal project templates can only include offerings that the person creating them has access to.
- The order review and terminate dialogs now have room for long names.
- Tooltips now appear correctly in fullscreen mode and separate windows.
- The form editor's settings panel no longer grows as the page scrolls.
- Third-party dependencies were updated to include security fixes.

### Core Component Activity

- **Waldur Mastermind**: [52 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.5-rc.15...8.1.5-rc.16) - proposal workflow and scoring features, pause attribution fixes, faster lists, and extensive code cleanup
- **Waldur Homeport**: [72 commits](https://github.com/waldur/waldur-homeport/compare/8.1.5-rc.15...8.1.5-rc.16) - Call designer, evaluator management, provider usage views, and disaster recovery interface refinements
- **Waldur Helm**: [1 commit](https://github.com/waldur/waldur-helm/compare/8.1.5-rc.15...8.1.5-rc.16) - setting to enforce re-authentication for identity provider staff
- **Waldur Docker Compose**: [1 commit](https://github.com/waldur/waldur-docker-compose/compare/8.1.5-rc.15...8.1.5-rc.16) - setting to enforce re-authentication for identity provider staff

---

## 8.1.5-rc.15 - 2026-12-22

### Highlights

This release extends the proposal and review workflow. Calls can now pre-assign experts who become active once their contract is signed, panel chairs can pick rapporteurs ranked by expertise match with conflicts of interest flagged, and applicants can decline optional award items while still accepting the award. The new Expert workspace lets experts read proposals, write reports and manage their profile, and a provider call desk gives service providers one place to follow demand, requests and awards. Operators get better views into site agent delivery and RabbitMQ health, and organization, project, offering and resource lists load much faster.

### What's New

- **Expert workspace**: Experts can read assigned proposals, write and submit reports, report conflicts of interest and see their role, draft progress and upcoming reports on the Tasks page. They can also manage their profile, availability and conflict-of-interest disclosures, including withdrawing a disclosure while keeping it on record.
- **Expert contracts**: Calls can pre-assign experts, who are activated and notified once both signatures on their contract are recorded. Experts see a call's proposals only under a signed contract, and the "Waiting for your contract" list shows only contracts that the call requires.
- **Rapporteur picking**: Domain panel chairs can pick rapporteurs from a round's available experts in the Expert workspace. Candidates are ordered by how well their expertise matches the proposal, show their workload and any conflict that rules them out, and each pick shows its contract and report status.
- **Per-round panel chairs**: Calls can appoint a different domain panel chair for each round.
- **Optional award items**: Call managers can mark requested offerings as optional to accept, and applicants can decline those items while accepting the award. Declined items are left out of the allocation outcome count.
- **Provider call desk**: Service providers can view their offerings in calls with rounds, limits, budget and request questions, along with demand totals, request commitments and award amounts. The sidebar is grouped by call stage, and staff can switch to any provider.
- **Call forms app**: Organizers can preview the whole application, use and keep their organization's form templates, see which forms belong to the call and link back to the call.
- **Summed form questions**: A number question can show the sum of other questions in its form, limited to answers the applicant is allowed to read.
- **Technical assessment amounts**: Hosting entities can record a recommended amount for each requested offering during technical assessment.
- **Notification inbox**: Users can see the notifications Waldur sent them, including ones matched by email address. The inbox can be turned on or off with a feature toggle.
- **Proposal contact emails**: Applicant mail can be copied to a proposal's contact emails, and mail rules accept extra addresses.
- **Site agent delivery health**: Staff and support can see where a site agent has not applied what Waldur asked, both in Administration and on the affected resource.
- **Chat calls**: Users can ask people in the chat to join a call, join straight from a toast, and see @room mentions highlighted. Calls now fit the space they are shown in.
- **Cookie consent and feedback export**: Each user's cookie consent decision is now stored, and feedback reports can be exported as an anonymised zip.
- **Terms of Service banner**: A top banner is shown while offering Terms of Service remain unaccepted.

### Improvements

- Call managers can extend one evaluator's contribution deadline on selected proposals and open the response to reviews for a subset of a round's proposals with its own deadline.
- Steps can hold individual reports at their deadline and complete once every report is in.
- Rating questions are scored on the call's scale segments.
- Only call managers see how many reviews are in, and the option to complete a step is offered only when the manager is allowed to complete it.
- Conflicts of interest are detected for evaluator role holders and candidates.
- A round's sent emails show read state and list proposals that received no result notice. Proposals can be exported as XLSX, and the round's Sent emails and Rounds tables have been tidied.
- Applicants can choose only the requested offerings available in the current round, and providers can see which rounds each call offering is open to.
- My proposals shows requested changes, and "Send back" has been renamed to "Decline review".
- The site agent admin pages name each agent's offering, recognise polling-only agents and show when each service was last active.
- RabbitMQ and PubSub views show consumers as unknown when the broker keeps no statistics, and return a clear error when the broker cannot be reached. Docker Compose now keeps RabbitMQ management statistics enabled.
- Resource flags record whether a grace period, usage limit or staff restriction set them. Grace period audit messages now include dates.
- The offering catalog can set up site-agent clusters, and each catalog link's CPU restriction now applies to an offering's software list.
- Organization, project, offering, order and OpenStack resource lists run far fewer database queries. For example, a page of OpenStack instances dropped from 257 queries to 14.
- Celery has been upgraded to 5.7.0, matrix-js-sdk to 45.4.0 and livekit-client to 2.26.3. Tuwunel has been bumped to v2.1.1 with a higher password login limit, LiveKit to v1.14.1 and RabbitMQ to 4.4.2. Token registration is closed on homeservers that use single sign-on.

### Bug Fixes

- Text in HTML-cleaned fields keeps the characters it was typed with, and existing data has been migrated to match.
- Document uploads are refused when the file's content is a different allowed format than its extension suggests.
- The ORCID connection state is now tied to the user and their profile and is checked on the callback. Connections finish at `/orcid-callback/` and return to the app that started them.
- Expired role grants are no longer matched by the organization and project role user filters.
- The "changes submitted" email no longer claims that parts were changed.
- A chat room stays usable after a message fails to send, and text added to the composer while a message is sending is kept.
- The resource page still loads when the policy that set its flag cannot be read.
- Query tables no longer refetch their list on every render.
- SLURM QoS swap defaults that the plugin does not support are no longer offered.

### Core Component Activity

- **Waldur Mastermind**: [106 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.5-rc.14...8.1.5-rc.15) - expert contracts and rapporteur picking, optional award items, per-round panel chairs, site agent delivery health, and faster serializers and filters
- **Waldur Homeport**: [75 commits](https://github.com/waldur/waldur-homeport/compare/8.1.5-rc.14...8.1.5-rc.15) - Expert workspace, provider call desk, Call forms templates and preview, notification inbox, and chat call improvements
- **Waldur Helm**: [5 commits](https://github.com/waldur/waldur-helm/compare/8.1.5-rc.14...8.1.5-rc.15) - Tuwunel, LiveKit, RabbitMQ and PostgreSQL version updates
- **Waldur Docker Compose**: [5 commits](https://github.com/waldur/waldur-docker-compose/compare/8.1.5-rc.14...8.1.5-rc.15) - RabbitMQ management statistics, Matrix SSO registration closure, and Tuwunel, LiveKit and RabbitMQ updates

---

## 8.1.5-rc.14 - 2026-12-18

### Highlights

This release introduces **infosystems**, a way for organizations to model the systems they run on top of their marketplace resources. Each infosystem can be split into environments, with its topology, availability and costs analyzed, and disaster recovery run through an external DR service. Call managers get more control over forms, including conditional requirements, hidden questions, drag-and-drop reordering and checks for setup mistakes. Operators can now load and maintain a catalogue of offerings from a file on every deployment.

### What's New

- **Infosystems**: Organizations can describe the systems they run as infosystems, each with production, staging, test or development environments made of components bound to marketplace resources. Infosystems have their own workspace, team roles (manager, viewer and DR service), audit log and project tab. They are behind feature flags that can be turned on for selected users.
- **Component discovery and topology**: A discovery wizard suggests components from the organization's resources, including the volumes attached to machines. Dependencies between components are detected from security-group rules, and connections that no rule admits any more are flagged. The topology graph can be downloaded as SVG or PNG, and components can be shared between infosystems of the same organization.
- **Resilience analysis**: The portal calculates availability from the availability promises along each service path, which providers can set on their offerings, and points out single points of failure. A "How it works" explanation is included.
- **Disaster recovery**: Admins can set protection policies with validated RPO and RTO, package stores and restore targets, and track backups, validations and recoveries step by step. Recovery plans and approval gates are supported, and signed validation reports can be shared through status links. Every DR operation now runs through an external DR service.
- **Costs and planning micro-app**: A price calculator works from staff-curated templates, with selectable runtime platforms, services and custom environments, and exports cost plans as CSV and PDF. A capacity forecast covers several years, and the plan wizard prices resizes, plan switches and additions by simulating the organization's next invoice.
- **Resilience and DR micro-app**: Resilience analysis and disaster recovery now live in their own micro-app, offered only while the matching modules are enabled for the user.
- **Offering catalogue from file**: Offerings can be loaded and kept up to date from a catalogue file at deployment time, with the same checks as the catalog API. This is supported in Helm (`waldur.offerings`) and Docker Compose (an optional read-only mount).
- **Site agent software catalogues**: Site agents can push their own software catalogues and record the versions installed.
- **Per-offering request questions**: Calls can ask offering-specific questions on each resource request, and applicants answer them in the resource request form.
- **Sent workflow emails**: Call managers can list and export the workflow emails sent for a round's proposals.

### Improvements

- **Checklist and form rules**: Questions now support conditional requirements, text length limits, whole-number answers, an export alias and autofill from the user's profile. A question's answers can be hidden from the applicant. In repeating groups, a question can be shown or hidden based on another answer in the same row.
- **Call forms app**: Form authors can reorder questions by drag and drop, preview a form as the applicant sees it, set up the Project details fields, and start a workflow step's form from a template, another step or a blank form. The app also shows setup mistakes that the form checks find.
- **Proposal submission**: Submission is refused when a stored PDF goes over a configurable page limit, or when a supporting document's content does not match its file extension. File answers upload as soon as they are picked, and only changed answers are saved.
- **Results visibility**: Calls can delay showing a step's outcome and report to applicants until results are published.
- **Call people**: Call managers can list everyone on a call with their positions, including panel chairs and evaluator roles. The support Users table can show and filter by any role and scope.
- **Terms of Service**: Consent is now asked only of the project team, and users see the Terms of Service of offerings they use through their project's resources.
- **Feedback reports**: Staff can now delete feedback reports and sort and filter them by collector, user, page and version.
- **Tokens**: A personal access token bound to a consumer can read the public catalog, and facet counts now respect a token's bindings.
- **Marketplace**: The offering component dialog has a unit factor field, and values below 1 are rejected. Order start dates can be set relative to today. Site agents that don't support offering releases now produce a warning instead of a refusal.
- **Tables and UI**: On phones, table tools move into a header menu. Usage bars turn orange at 80% and red at 100%, and table padding and typography are more consistent. The All settings page has been removed in favour of header search and Overridden settings.
- **Translations**: Hundreds of German strings were corrected, and the infosystem and DR screens are now translated into German and Estonian.

### Bug Fixes

- Offering imports over existing offerings work again after the new permission checks.
- Overlapping billing simulations for the same organization no longer deadlock.
- Clearing a checklist answer now saves it as cleared, and "is one of" conditions keep every selected option.
- Whitespace around agent backend settings is now trimmed on save.

### Core Component Activity

- **Waldur Mastermind**: [246 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.5-rc.13...8.1.5-rc.14) - infosystems with DR, availability and cost estimation; checklist answer rules; offering catalogue loading; software catalogue push; concurrency and locking hardening.
- **Waldur Homeport**: [263 commits](https://github.com/waldur/waldur-homeport/compare/8.1.5-rc.13...8.1.5-rc.14) - infosystem workspace and topology; the Resilience and DR and Costs and planning micro-apps; Call forms improvements; table and translation polish.
- **Waldur Helm**: [1 commit](https://github.com/waldur/waldur-helm/compare/8.1.5-rc.13...8.1.5-rc.14) - load an offering catalogue from `waldur.offerings`.
- **Waldur Docker Compose**: [3 commits](https://github.com/waldur/waldur-docker-compose/compare/8.1.5-rc.13...8.1.5-rc.14) - optional read-only offering catalogue mount; Keycloak bumped to 26.8.3 for CVE fixes.

---

## 8.1.5-rc.13 - 2026-12-13

### Highlights

Call managers can now plan round schedules on a working-day calendar, subscribe to call dates through a personal iCal feed, and edit their call's own application and step forms in the new Call forms app. Users can see the notifications sent to them, each with a read state and a retention period, and secrets are now kept out of the email log. Operators can see when a site agent is running an out-of-date configuration and needs a restart, and orders now reach site agents more reliably.

### What's New

- **Working-day schedules**: A round's step deadlines are now counted on the call-managing organization's working calendar. Managers can edit that calendar and its days off, and adjust each step's schedule from the timeline or the Steps panel. Dry runs and mail previews use the same calendar and show their deadlines as dates.
- **Call calendar and iCal feed**: A call's rounds and dates appear on a month calendar, and each user can manage a personal calendar feed.
- **Call forms app**: Call managers can edit their own call's application form and step forms in a dedicated app. A new form can start from a template, from another call's form, or blank. Forms that people have already answered still accept safe changes.
- **Duplicating forms**: Checklists and individual questions can be duplicated, including their onboarding field mappings, and duplicating a call also copies its forms.
- **Expert workspace**: A new Expert workspace app has a Tasks page. Evaluators can check a proposal for conflicts of interest and report one. Calls support expert contracts, and the reason a role was granted is now recorded and shown.
- **Search for calls, proposals and reviews**: The top-bar search finds calls, proposals and reviews by free text. Call managers can find every published call and open reviews directly on the review page.
- **Notification inbox**: Each notification is recorded per recipient, with a read state, an API, filtering by section and a configurable retention period, which can be set from the Helm chart or Docker Compose. When staff turn it on, users can also see the notifications sent to their email address.
- **Offering templates with usage policies**: Offering templates can include a SLURM periodic usage policy, which is shown in the template list and on the Review step. A template parameter can now fill a required nested agent setting.

### Improvements

- Site agents now record which configuration version each process loaded and are told what has drifted. The UI shows whether an agent needs a restart to load the current configuration.
- Orders created in the executing or pending-provider state are now published to site agents, and stale executing orders are sent again.
- Site agent subscription queues now use RabbitMQ quorum queues instead of classic queues.
- Generate Site Agent Config now lists all of the provider's site agent offerings, and the Waldur API URL in the generated file accepts service-name hosts.
- Deleting an organization policy now lifts the restrictions it placed on its resources. Pauses and downscales made by staff are recorded, so policies that do not cover a resource leave them in place.
- A quarterly limit is now billed for the full quarter when a resource is created mid-quarter.
- Proposal pages show the application form's sections as boxes and group the header actions in one menu. Call managers can open the call's edit page from a proposal.
- Review actions are offered only to the reviewer and staff, and the review page explains to anyone else whose review they are viewing.
- When creating a chat room, only organizations with eligible projects are offered. A refresh button was added to the project chat card, and messages from signed-out devices can be read without reloading the page.
- The mobile filter sheet now matches the design, and the Offerings menu is grouped by category group.
- Demo presets can load their OpenStack clouds into OpenStack emulators, configurable through Helm and Docker Compose. Every demo account gets a project chat that survives preset reloads.
- Django has been upgraded to 6.0.11, and orjson has been replaced with the patched meteorjson fork.

### Bug Fixes

- Passwords, tokens and links that contain them are no longer stored in the email log. Notifications whose secret was removed from the stored copy are marked as such.
- An applicant's answers are now saved when they submit an applicant step.
- Saving one component's usage through an out-of-date resource no longer overwrites the current usage of the other components.
- A remote resource creation that never reached a project that has since ended is now cancelled.
- A dedicated agent user's names are now shortened to fit their database fields.
- A chat room alias now moves to the project's new room when the old room is left behind. The old dehydrated chat device is kept until its room keys are backed up.

### Core Component Activity

- **Waldur Mastermind**: [62 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.5-rc.12...8.1.5-rc.13) - Working-day round schedules, call calendar feeds, call-owned forms, conflict-of-interest reporting, a notification inbox, site agent configuration drift detection, and an internal rework of how offering option types are declared and validated
- **Waldur Homeport**: [45 commits](https://github.com/waldur/waldur-homeport/compare/8.1.5-rc.12...8.1.5-rc.13) - Call forms and Expert workspace apps, calendar and schedule editing, call and proposal search, site agent restart status, proposal page layout, mobile filter improvements
- **Waldur Helm**: [2 commits](https://github.com/waldur/waldur-helm/compare/8.1.5-rc.12...8.1.5-rc.13) - Notification retention setting and the demo presets' OpenStack emulator mapping
- **Waldur Docker Compose**: [2 commits](https://github.com/waldur/waldur-docker-compose/compare/8.1.5-rc.12...8.1.5-rc.13) - Notification retention setting and the demo presets' OpenStack emulator mapping

---


## 8.1.5-rc.12 - 2026-12-11

### Highlights

This release gives call organisers and form authors much more control over checklist forms. Forms can now have titles, instructions and sections, count limits, PDF page limits, rules that apply across the rows of a repeating group, and phone numbers checked for the right format. Proposal calls can name panel members and reviewers for each round, keep domain panels to their own proposals, and record expert contracts. Script-based offerings have been hardened against leaked secrets and unsafe endpoints. Revealing an API key or an initial password now requires users to confirm their identity again.

### What's New

- **Checklist layout elements**: Forms can now include titles, instructions and section elements, and each section of a call's form appears as its own card on the proposal form.
- **Answer limits**: Form authors can set minimum and maximum counts on multi-select and multiple-file questions, and a page limit on PDF uploads. These limits can be edited in the question editor and are enforced by the server.
- **Repeating group rules**: Repeating groups can set a limit on a column's total and require unique values in a column. An answer elsewhere in the form can also show or hide a column, and stored rows are checked again when a hidden column becomes visible.
- **Phone number answers**: Phone answers now ask for a country code, are validated, and are stored in the standard international (E.164) format.
- **Round-scoped call teams**: A call can name its panel members and reviewers for each round, and the UI shows whether the call's team scope is locked.
- **Domain panels and expert contracts**: A call can keep each domain panel to its own proposals. Each expert's signed contract is recorded per cut-off, and access to a cut-off is granted only after the contract is signed.
- **Per-step mail wording**: Call managers can word a workflow step's email for that step alone, check the wording's variables and send themselves a preview.
- **Supporting documentation formats**: A call can restrict which file formats are accepted for supporting documentation.
- **Project costs for managers only**: Organizations can choose to show project costs only to managers.
- **Invitations**: Organizations can let users accept project invitations before the project starts. Reminders are sent a configurable time before an invitation expires.
- **Offering lint**: Offerings can now be checked for data that breaks cost estimates.
- **ERC panel preset**: The ERC panel structure is now available as a science-domain preset.

### Improvements

- **Step-up re-authentication**: Revealing a resource API key or an offering user's initial password now asks users to confirm it's them, including inside micro-apps.
- **Proposal submission**: Unanswered required questions are listed under Submit, and each one links to its question. The list also includes answers the server rejected as invalid, and uploaded files now show as uploaded after Save as draft.
- **Proposal form**: Every checklist question type now renders on the proposal form, and number limits are checked before saving. Wide repeating groups are shown as cards, and checklist guidance is rendered as Markdown with clickable links.
- **Contribution declined notification**: Call templates now send a notification when an evaluator declines their contribution, with labels in German, Estonian and Lithuanian.
- **EuroHPC call templates**: The templates now show the review and decision steps to applicants.
- **Expiry emails**: Operators can set the default number of days before a resource's end date that expiry emails are sent.
- **Order summary**: The order summary dialog now shows the monthly total.
- **Offering account messages**: Service provider messages on offering accounts now appear in the global bar.
- **Search and filters**: Admin checklists, the provider compliance overview and project metadata compliance details can now be filtered by name. Tables send a single request when they open or when their search changes.
- **Mobile dialogs**: On phones, dialog footer buttons are stacked full-width with the primary action on top and Cancel last, and the feedback button stays beside an open chat panel.
- **Demo data**: The structure export and import commands now carry uploaded files, the reviewer side of call management and the new form settings.

### Security

- **Script offerings**: Environment values in script offerings are encrypted at rest and redacted from order output and error messages. Exported secret options are now restricted, and script files are kept separate between runs in Docker mode. Kubernetes Jobs are hardened, and pulls requested by consumers are throttled.
- **Resource endpoints**: Access endpoints returned by offerings are validated, and the UI no longer links endpoints that could run scripts or open another host.
- **AI answers**: Raw HTML in AI model answers is now shown as text, and no images are loaded from it.
- **Plans and remote users**: Orders for archived plans, or for plans closed to the organization's groups, are refused. Only users who have accepted the Terms of Service are pushed to a remote Waldur.
- **Dependencies**: LiveKit is updated to v1.14.0 in the Helm chart and Docker Compose, and the css-what dependency is updated to clear OSV advisories.

### Bug Fixes

- Creation orders still pending after their end date has passed are now cancelled, and scheduled termination skips end-date requesters it would refuse.
- When a plan or its limits change, the invoice now bills the old plan and limits up to the date of the change.
- Fixed a dry run's transaction timer stopping later dry runs.
- Feedback reports can be searched by the reporter's name again.
- Fixed call validation errors in the Django admin.
- Software module names are now resolved against an offering's own catalogues.
- Fixed list filters and orderings that pointed to missing fields, and removed duplicate-row workarounds from list filters across the API.

### Core Component Activity

- **Waldur Mastermind**: [70 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.5-rc.11...8.1.5-rc.12) - Checklist form features, round-scoped call teams and expert contracts, security hardening for script offerings, step-up re-authentication, and refactoring of marketplace catalog and order logic.
- **Waldur Homeport**: [50 commits](https://github.com/waldur/waldur-homeport/compare/8.1.5-rc.11...8.1.5-rc.12) - UI for the new checklist features, proposal form sections and submission guidance, re-authentication prompts in micro-apps, and mobile dialog layout.
- **Waldur Helm**: [2 commits](https://github.com/waldur/waldur-helm/compare/8.1.5-rc.11...8.1.5-rc.12) - LiveKit security update; the format of `marketplace.script.dockerImages` is now documented and checked.
- **Waldur Docker Compose**: [2 commits](https://github.com/waldur/waldur-docker-compose/compare/8.1.5-rc.11...8.1.5-rc.12) - LiveKit security update; post-quantum key exchange is now checked in CI and documented.

---


## 8.1.5-rc.11 - 2026-12-09

### Highlights

This release makes changes to marketplace resources safer when several requests arrive at once. Terminations, limit updates, plan switches, renewals, restores and option changes now re-check the resource while it is locked, so two requests that race can no longer both place an order or overwrite each other. Service providers and support staff can now see offering user warnings on dashboards and offering pages. Proposal emails now show the time zone for every time they mention.

### What's New

- Service providers and support staff can see offering user warnings. Warning badges appear on offering user lists, a banner shows on offering pages, and the provider and support dashboards have an "accounts needing attention" card.
- SLURM policies offer "None" as a limit type.
- Every time in a proposal and review email now shows its time zone, including deadlines, round openings and digests.

### Improvements

- Two requests on the same resource can no longer both place an order. This covers terminations, limit updates, plan switches, renewals and restores.
- Moves, end dates, prepaid dates, slugs, the paused and downscaled flags, and member-access restrictions are now saved without overwriting a value that another request just changed.
- Approved end-date change requests and proposal extensions now set end dates the same way as direct edits, including the lock and the notification.
- Reallocating limits between resources in opposite directions no longer deadlocks.
- Option changes check uniqueness and pending changes at the moment they are saved.
- Order previews in the AI chat assistant now run the same checks as real orders, including new resources, plan changes and terminations, so a preview and the order it leads to cannot disagree.
- Proposals and the marketplace now use the same check to decide whether an offering can be ordered.
- Automatic terminations are now ordered directly and no longer go through the terminate endpoint.
- The portal and the micro-apps now share one language menu with country flags.
- Micro-apps now use the deployment's favicon, as the main portal does.
- The feedback dialog is simpler, and all feedback is managed on one page.
- Table filter chips now wrap inside their card, and table expand arrows are drawn in one muted grey.

### Bug Fixes

- A request to update resource options that sends no options no longer erases the existing options.
- A caller who may not order a limit-setting option change is told about that before any other validation error, as before.
- Replacing resource endpoints no longer mixes in endpoints from a second replacement that runs at the same time.
- Resource commands no longer undo changes made to the underlying resource and no longer send unnecessary termination emails.
- Attaching an OpenStack floating IP to a port can now pick the fixed IP itself and can replace a floating IP that is already attached.
- Names with no letters or digits now get a usable slug.

### Core Component Activity

- **Waldur Mastermind**: [24 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.5-rc.10...8.1.5-rc.11) - resource and order changes moved to one service layer with locking, order events published after commit, time zones in proposal emails, OpenStack floating IP and slug fixes
- **Waldur Homeport**: [7 commits](https://github.com/waldur/waldur-homeport/compare/8.1.5-rc.10...8.1.5-rc.11) - offering user warnings, shared language menu, simpler feedback, "None" SLURM limit type, micro-app favicons, table polish

---

## 8.1.5-rc.10 - 2026-12-08

### Highlights

Service providers can now publish versioned releases of an offering, and customers can pick a release when ordering and change it later on an existing resource. Call managers get more flexible proposal forms: question blocks that applicants can repeat, a not-empty condition for question dependencies, a review score scale set per call, and several science fields with shares on one proposal. Approving resource change requests and billing resources are more reliable, and the portal works better on phones.

### What's New

- **Offering releases**: Providers can publish SemVer releases with changelogs for an offering. Customers can choose a release when ordering, through a dedicated step or a Release input, and change the release of an existing resource. Releases are turned on in the offering's Operations settings, and the site agent configuration can enable release changes. A cluster option can hide the Kubernetes version.
- **Repeating question blocks**: Applicants can repeat a block of questions in call forms.
- **Not-empty question condition**: A question can depend on whether an earlier question has any answer.
- **Per-call review score scale**: Each call can set its own scale for review scores, and review dialogs, reports and notifications follow it.
- **Multiple science fields**: A proposal can list several science fields, each with a share.
- **Conditional offering inputs**: Providers can show an offering input only when an earlier input has a value.
- **Reorder offering inputs**: Providers can reorder an offering's user inputs and resource options, and orders show submitted fields in that order.
- **Federated OpenStack access**: Project members can get their own access to OpenStack tenants. OpenStack offerings have new settings to configure this.
- **Offering user warnings**: Service providers are warned about offering users that are missing or unhealthy.
- **SLURM policies without limits**: A SLURM periodic usage policy can be set to apply no SLURM limit.
- **Micro-app settings and feedback**: Staff can set the settings each micro-app declares, and switch feedback on per micro-app. Micro-apps now have the portal's feedback widget, including screenshots and the screenshot editor. The feedback inbox can be filtered by micro-app, and changes to these settings are recorded in the audit log.
- **Extra Django settings in Helm**: The Helm chart can append your own Django settings to `override.conf.py`.
- **Site agent in Docker Compose**: An optional Docker Compose profile runs the site agent in the stack.

### Improvements

- Awarded-project roles are retired. Project manager, admin and member roles are used instead.
- Providers can suggest a resource name for offerings they manage, including draft offerings.
- Component usage shows the plan period it belongs to.
- In the order form, an input step stays open while a required input is empty.
- Start and end date checks count from the local date.
- The structure export and import commands now keep proposal history, call panels, review criteria, drawn-down credits and creation times. They import answers faster and tell operators to restart the API and workers after roles are replaced.
- Phone layouts are better: compact detail-page headers, table toolbars that fit in two rows, full-width nested tables, scrollable tab strips and an administration dashboard that fits the screen.
- Micro-apps show the deployment's branded logo and offer only the enabled languages in their language menu.
- The security update notice names the earliest affected release.
- The project end date dialogs explain in plain words what the end date does to resources.
- Kubernetes node groups are named by their translated profile, and new strings are translated into Estonian, German and Lithuanian.

### Bug Fixes

- A limit or end date change request can no longer be approved twice or approved after its author withdrew it. A request that was already decided now returns a conflict.
- A limit change saved on a terminated resource is no longer billed. Resources are now billed from explicit lifecycle events.
- Creating an offering with a Resource reference input no longer fails.
- Null resource options are rejected with a validation error.
- An offering's options order now stays consistent with its options.
- Flags that per-resource SLURM evaluation sets or lifts are attributed to the policy and the system robot.
- The white area below the footer is gone, and the screenshot editor now opens in about a third of a second instead of two.
- Offering owners are no longer shown an editor for the organization grace period.

### Core Component Activity

- **Waldur Mastermind**: [52 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.5-rc.9...8.1.5-rc.10) - offering releases, call form and review scale features, science fields, safer change request decisions, event-based billing and marketplace modularization
- **Waldur Homeport**: [74 commits](https://github.com/waldur/waldur-homeport/compare/8.1.5-rc.9...8.1.5-rc.10) - release management UI, proposal form features, micro-app settings and feedback, input reordering and phone layout improvements
- **Waldur Helm**: [3 commits](https://github.com/waldur/waldur-helm/compare/8.1.5-rc.9...8.1.5-rc.10) - support for appending Django settings to `override.conf.py`
- **Waldur Docker Compose**: [1 commit](https://github.com/waldur/waldur-docker-compose/compare/8.1.5-rc.9...8.1.5-rc.10) - optional site-agent profile

---

## 8.1.5-rc.9 - 2026-12-04

### Highlights

This release makes ordering simpler and token management safer. The marketplace now shows one virtual machine entry and one volume entry per OpenStack cloud, and order forms split their inputs into steps by group. Kubernetes cluster ordering gets firewall nodes, per-site worker counts and stricter flavor limits. Staff can now manage the tokens of site-agent service accounts, and one agent token can serve several offerings. Event lists stay fast in large organizations, and SLURM command history no longer grows without limit.

### What's New

- **One marketplace entry per OpenStack cloud**: the marketplace now shows a single VM entry and a single volume entry for each OpenStack cloud. You choose the private cloud inside the order form.
- **Order inputs that refer to existing resources**: providers can add an order input that points to a resource the customer already has in another of the provider's offerings. Such references can be picked and edited in orders, resource option dialogs, bulk option edits and proposal resource requests.
- **Order inputs shown as steps**: an offering's order inputs now appear as one step per group in the deploy form.
- **Kubernetes cluster ordering**:
    - Clusters are ordered as a number of workers per site, using one flavor.
    - Clusters can include firewall nodes, configured the same way as load balancer nodes.
    - Only worker flavors within the offering's maximum vCPUs and RAM are offered.
    - Providers can turn off the public and administrative access rules.
    - The cluster form is translated into Estonian and German.
- **Organization-wide order auto-approval**: an organization can set a cost limit for automatic order approval that applies to all its projects. The order form and orders list show which rule applies.
- **Service account token management**: staff can list, rotate and revoke the tokens of dedicated agent users, from the site-agent administration pages.
- **Shared site-agent tokens**: one dedicated agent user and its token can now serve several offerings, and targets can be added to an existing token.
- **Tokens for identity-provider users**: users who sign in only through an identity provider can now create and rotate personal access tokens. The token wizard also states whose token it is when it is created for a new agent user.
- **Feedback settings**: the Feedback settings group is now shown in Administration.

### Improvements

- Event lists load quickly in large organizations thanks to new database indexes. When a list total is capped, it is shown as a lower bound, and the export dialog says where the export stops.
- SLURM command history is now limited in size and cleaned up regularly, which keeps lookups of recent commands fast.
- SLURM periodic usage policies no longer set fairshare, and the policy UI no longer says that they do.
- If account creation fails for one offering user, accounts are still created for the other users, and the failure is recorded as an event.
- Dashboard charts work better on phones: usage bars are shown sideways, the team trend is shown as a line, and labels stay readable. Desktop charts look the same as before.
- Cards in light mode now always have a border, app icons in the shortcuts menu are grey, and the version upgrade icon in the footer lines up with the backend health icon.
- The call management form explains why an offering without plans cannot be added to a call.
- The `resource_renewal` demo preset keeps its end dates current and uses only fictitious users.
- Helm: PostgreSQL backups now use rclone instead of the archived MinIO client.

### Core Component Activity

- **Waldur Mastermind**: [28 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.5-rc.8...8.1.5-rc.9) - aggregated OpenStack offerings, resource-reference order inputs, service account token management, faster event lists, limits on SLURM history, and a large marketplace module-boundary refactoring.
- **Waldur Homeport**: [31 commits](https://github.com/waldur/waldur-homeport/compare/8.1.5-rc.8...8.1.5-rc.9) - grouped order steps, Kubernetes cluster form updates, agent token management UI, organization auto-approval, mobile dashboard charts, and shared layout and shell packages for micro-apps.
- **Waldur Helm**: [1 commit](https://github.com/waldur/waldur-helm/compare/8.1.5-rc.8...8.1.5-rc.9) - PostgreSQL backups now use rclone.

---

## 8.1.5-rc.8 - 2026-12-02

### Highlights

This release adds a built-in feedback system. Users can send feedback with an annotated screenshot from any page, and staff can sort and answer reports from a shared inbox. Kubernetes ordering gets more flexible: customers can pick their own VPC and subnet for each datacenter, order workers per site, and use firewall nodes, while providers gain more control over the limits and defaults. Organizations can set one order auto-approval cost limit for all their projects, and staff can have finalized invoices emailed to customers automatically.

### What's New

- **Feedback widget and inbox**: Users can send feedback from any page with a sentiment, a picker to select a page element, and a screenshot they can mask and annotate. They can follow replies under Profile > My feedback. Staff sort reports in a feedback inbox and use audience rules to choose who sees feedback collectors and surveys. They can preview who unsaved rules would reach.
- **Organization-wide order auto-approval**: An organization can set one cost limit for automatically approving orders, and it applies to all of its projects.
- **Required start dates**: An offering can require a start date on creation orders. The order form limits which dates can be picked, and the date can be edited on the order later.
- **Automatic invoice sending**: When staff turn it on, finalized invoices are emailed to customers automatically. The support invoices page now lists invoices from all organizations.
- **Chat notifications, phase 2**: Members get an email digest of chat asks and can unsubscribe from it. Desktop notifications are new, and chat and email notifications can be set per room.
- **My infrastructure app**: A new standalone app gives an overview of virtual machines, Kubernetes clusters and usage, and lets users request new VMs.

### Improvements

- **Kubernetes cluster ordering**:
    - A Kubernetes order can use the project's own VPC, network and subnet for each datacenter.
    - A cluster can be ordered as a number of workers per site, all with one flavor.
    - Firewall nodes are available and are configured the same way as load balancer nodes.
    - Providers can set maximum vCPUs and RAM for worker nodes.
    - Providers can turn off a cluster's public and administrative access rules.
    - A node group can combine worker and storage roles, and the node group profiles have clearer names.
    - An offering option can be shown or hidden based on a single key inside the Kubernetes cluster option.
- **Support tickets**:
    - A support offering can choose its ticket description format, including writing the create-order ticket as one YAML document with Kubernetes sites spelled out.
    - An offering's order inputs can be sorted into fixed groups, and tickets list them by group.
    - Ticket text is kept exactly as written.
    - The ticket footer names the order's resource.
    - Links use the service desk's own link syntax.
- **OpenStack floating IPs**: An instance's floating IP is taken from the external network of its subnet's router. The cloud's and the organization's default external networks also count as allowed external networks for this.
- **SLURM policies**: A policy now picks its resources with a single rule, used both when it is evaluated and when settings are synced. Its actions apply only to the resources it covers.
- **Admin dashboard**: The admin dashboard has the new design, and avatars have a thin border.
- **Demo presets**: Exporting a demo setup now includes call workflows and the call and proposal roles.
- **Site agent plugin catalogue**: Updated with the Nextcloud OIDC settings.
- **Multi-select fields**: These now show as many selected items as fit the field's width.

### Bug Fixes

- Only staff can set `disabled_resource_actions` when creating an offering.
- Clearing an optional field in a form now actually clears the saved value.
- The Bot badge now shows for room creators in rooms that use Matrix room version 12.
- Frontend dependencies `tar` and `ws` are pinned to patched versions to clear security scan findings.

### Core Component Activity

- **Waldur Mastermind**: [47 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.5-rc.7...8.1.5-rc.8) - Feedback audience rules and reports, Kubernetes ordering options, organization-wide order auto-approval, automatic invoice sending, chat email digests, OpenStack floating IP selection, SLURM policy coverage, and a large reorganization of the marketplace code into separate modules.
- **Waldur Homeport**: [16 commits](https://github.com/waldur/waldur-homeport/compare/8.1.5-rc.7...8.1.5-rc.8) - Feedback widget and inbox, desktop chat notifications, VPC selection for Kubernetes, the My infrastructure app, support invoices page, and admin dashboard redesign.
- **Waldur Helm**: [1 commit](https://github.com/waldur/waldur-helm/compare/8.1.5-rc.7...8.1.5-rc.8) - Fix to the bundled RabbitMQ test script only.
- **Waldur Docker Compose**: [1 commit](https://github.com/waldur/waldur-docker-compose/compare/8.1.5-rc.7...8.1.5-rc.8) - Removed the logger service.

---

## 8.1.5-rc.7 - 2026-12-01

### Highlights

This release makes prepaid billing predictable. Prepaid periods are now priced in calendar months, and limit changes are priced the same way as renewals, volume discounts included. The amount shown when ordering a limit change is recorded on the order and matches the invoice. Service providers can choose to show their supplier details to consumers. Users can now hold roles only on individual resources, and staff receive a new weekly operator report.

### What's New

- **Supplier details on purchases**: Service providers can opt in to show their supplier details to consumers. The details appear on order summaries, in the change-limits dialog and in the renewal review step.
- **Resource-level roles**: Users who hold only a resource or resource-project role are now fully supported. Those roles can be managed from the resource's team tab.
- **Resource roles for identity providers**: A new endpoint lists a user's resource roles for identity provider integrations.
- **Weekly operator report**: Staff can receive a weekly email report. It starts with last week's purchase orders, and an offering-level switch includes or excludes an offering. The report settings are in the administration area.
- **Invitation audit events**: Invitation lifecycle events are recorded in the audit log and shown in the UI's event categories.
- **Offering grace period**: Staff can set a grace period for an individual offering.

### Improvements

- **Prepaid pricing in calendar months**: Prepaid periods and limit changes are priced by whole calendar months, with the same volume discount a renewal gets. The UI shows charges for the months they cover.
- **Limit-change quotes match invoices**: The backend calculates the price of a prepaid limit change, records it on the order and shows it in the order details. One-time limit changes are labelled as one-time instead of per plan unit.
- **Total-period limit billing**: A change to a total-period limit is billed in the same units as its first charge. A lowered limit is refunded at the discount it was charged at, invoice items record their period details, and historical allocation is counted net of decreases.
- **Readable support tickets**: Order attributes in tickets are formatted as YAML, HTML is cleaned, and the format is chosen per service desk. Membership-change tickets include the role's description.
- **Image downscaling**: Brand icons, whitelabeling logos and avatars are downscaled on upload. A management command downscales images that were uploaded earlier.
- **Custom role checks**: Importing roles now warns when custom roles drop permissions that the shipped defaults grant.
- **Order events**: A "requested" event is now logged for new update and terminate orders.
- **SLURM periodic settings**: Settings are now sent to offerings that use a unified site-agent queue, and only when a site agent is listening on the offering.
- **OpenStack self-heal**: Unused duplicate per-tenant OpenStack offerings are merged by self-heal, and no new duplicates are created.
- **UI polish**: Table first columns are shown in primary text and the remaining columns muted. Card descriptions now sit in the card header. Several new shared UI components were added.

### Bug Fixes

- When a purchase creates the month's invoice, other resources are billed as the monthly invoice would bill them. Limits replaced by a change are billed up to the date of the change.
- Fixed duplicate SMAX comments when a sync and another writer save the same comment at once.
- Internal requests no longer attribute later audit events to the wrong user.
- The offering admin page no longer lists every user.
- A service account's notification email can now be cleared.
- Prices are hidden in the resource "View change" dialog when billing information is concealed.
- An inherited limit plan is now described by its components' limit period.
- Offering screenshots without a thumbnail are now displayed.
- Helm: the bundled RabbitMQ's IPv6 settings are applied only on IPv6-only pods.

### Core Component Activity

- **Waldur Mastermind**: [45 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.5-rc.6...8.1.5-rc.7) - prepaid billing accuracy, supplier details, resource-level roles, operator report, and the marketplace split into domain modules
- **Waldur Homeport**: [19 commits](https://github.com/waldur/waldur-homeport/compare/8.1.5-rc.6...8.1.5-rc.7) - prepaid charge display, supplier details, resource team role management, operator report settings and UI component updates
- **Waldur Helm**: [3 commits](https://github.com/waldur/waldur-helm/compare/8.1.5-rc.6...8.1.5-rc.7) - bundled RabbitMQ IPv6 fix and a nightly upgrade test

---

## 8.1.5-rc.6 - 2026-11-29

### Highlights

In this release the AI assistant and MCP clients can explain failed or stuck orders, diagnose resources, and say why a user can or cannot act on an object. They can also forecast when an allocation or credit runs out. Placing an order through the assistant is now safer: you see a preview first, and a VM order goes through only after the server confirms it. Call managers get bulk step decisions with a preview, panel evaluation exports, and archived calls that stay read-only. Service providers can import an existing site agent configuration file and create site-agent offerings from templates in a wizard.

### What's New

- **AI assistant and MCP:**
    - The assistant and MCP clients can explain failed and stuck orders, diagnose resources, and explain why a user can or cannot act on an object.
    - The assistant can list everything waiting on the user across all their roles.
    - The assistant can forecast when an allocation or credit will run out at the current rate.
    - The assistant can show a user's roles, reach, identities and findings, limited to what the caller is allowed to see.
- **Safer orders from the assistant:**
    - You can preview an order, plan change or termination in the assistant before it is placed.
    - VM orders are placed only after a confirmation that the server issues and the portal sends back.
- **Proposals:**
    - Call managers can decide a workflow step for many proposals in one server-side run, with a preview and a results view.
    - Call managers and panel chairs can download panel evaluation sheets that include every step's contributions.
- **Site agent configuration:**
    - Service providers can import an existing site agent configuration file into an offering's agent configuration and review the changes before applying them.
    - Site-agent offerings can now be created from a template in a wizard, which includes choosing the backend for each agent role. The wizard also shows what is left to set up.
- **Kubernetes on OpenStack:** Providers can fix the OpenStack sites of a Kubernetes cluster, and the order and configuration forms support this.
- **OpenStack billing:** OpenStack offerings have a new toggle that leaves stopped instances out of usage-based compute billing.
- **Grace periods:** Each offering can now set its own grace period, and the project-ending notification reflects it.

### Improvements

- Prepaid renewals now get the volume discount, and the renewal cost breakdown and order details show it.
- The call page now tells an applicant who has reached the proposal limit why they cannot apply.
- Proposals of an archived call are now read-only everywhere, including reviews, discussions, step actions and bulk actions.
- Usage history is shown in display units and monthly peaks are labelled.
- The administration features page has been reworked:
    - User-scoped features offer Off, Everyone or Selected users.
    - Rules are edited from a dedicated button and a cleaner table.
    - Empty rules can no longer be created.
    - The identity provider claims editor has been rebuilt.
- At OAuth consent, staff and support users are now warned that the app will get their role's access, and their role scope is granted.
- AI assistant tools now follow the same personal access token and network rules as the REST API.
- Orders are now narrowed by a personal access token's bindings.
- MCP tool calls are recorded once per token, address and tool in each time window, along with the outcome. The event log now shows readable reasons when an MCP token is rejected.
- MCP clients now get usage instructions, and portal-only tool text is no longer sent to them.
- The generated site agent configuration now:
    - Enables periodic limits and points to the agent token.
    - Takes SLURM's `cluster_name` from the offering's backend ID when it is missing.
    - Fills in the SLURM defaults when an offering gets its first agent role.
- Site agent configurations can now be retrieved for a provider's offerings selected by backend ID.
- Instances imported together with an OpenStack tenant now also bring in their security groups, ports and floating IPs.
- Supporting documents now show their link and size without loading the file content, and the API exposes each document's content hash.
- Links to user agreements that have no content are now hidden.
- A service provider's public profile and its provider workspace now link to each other.
- Helm: Calls to remote Waldur instances can now use the egress proxy, which can tunnel by hostname. The docs also explain that `trustedProxyCount` sets the client address the MCP server checks.

### Bug Fixes

- A robot account now stays on the resource it was created for, and protected fields are now enforced wherever they are declared.
- A remote order that waits for its project or start date now keeps executing locally.
- Resources are re-evaluated when an offering's action on reaching its usage limit changes.
- Limits are now read correctly when a limit change or renewal is sent with a purchase order.
- The assistant's credit tools now report the live credit balance.
- Fixed several call workflow usability issues found in the first round of user testing, including duplicate document uploads and workflow step configuration.
- The portal now checks rights for requesting and setting end dates the same way the backend does.

### Core Component Activity

- **Waldur Mastermind**: [48 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.5-rc.5...8.1.5-rc.6) - New AI assistant and MCP diagnostic tools, confirmed and previewed orders, proposal bulk decisions and exports, site agent configuration import, offering grace periods, and continued modularization of the codebase.
- **Waldur Homeport**: [43 commits](https://github.com/waldur/waldur-homeport/compare/8.1.5-rc.5...8.1.5-rc.6) - Reworked feature rules administration, template-based offering wizard, agent configuration import, proposal bulk decisions and panel exports, and usage chart improvements.
- **Waldur Helm**: [4 commits](https://github.com/waldur/waldur-helm/compare/8.1.5-rc.5...8.1.5-rc.6) - Egress proxy support for remote Waldur calls, postgres chart update, uvk-everypay security update pin, and MCP docs.

---

## 8.1.5-rc.5 - 2026-11-26

### Highlights

Staff can now manage versioned offering templates and create draft offerings from them. Offerings can also ask customers for networks in CIDR form, an IPsec VPN configuration and secrets, and customers can allow-list a Kubernetes cluster's outbound destinations. Prepaid renewals are now priced by what the customer has already paid for, and the cost preview shows the charge for the rest of the current term on its own line. Operators can turn features and micro-apps on for selected users. Several security changes also landed: Waldur now reads client addresses only from a trusted proxy, and the login-failed and logout-failed pages no longer show text taken from the URL.

### What's New

- **Offering templates**: Staff can manage versioned offering templates and presets in Administration, save an existing offering as a template, and create a draft offering from one. Template checks show their findings in the template view.
- **New offering option types**: Offerings can ask customers for networks in CIDR form, an IPsec VPN configuration and secrets. Secret values are stored encrypted, and authorised users can set and reveal them from the resource page.
- **Kubernetes egress rules**: Customers can allow-list a Kubernetes cluster's outbound destinations when ordering and later on the resource. The single-datacenter and multi-datacenter Kubernetes option types are merged into one.
- **Per-user features and micro-apps**: Operators can turn features and micro-apps on for selected users through rules managed in Administration. Every micro-app now ships in every image and is enabled at runtime.
- **Login page announcements**: Admin announcements can be shown to signed-out visitors on the login page when they are flagged for it.
- **Public IP search**: The public IPs of floating IPs and router gateways are mapped and searchable. They appear in the floating IP and port tables and in the header search.
- **Offering user initial password**: Waldur can store an offering user's initial password so that the user can reveal it. Offering users also show whether the Waldur account is active.
- **Resource API key spending**: A chart shows what resource API keys spend over time.
- **Site agent bootstrap**: The site agent configuration dialog can generate a bootstrap file that tells the agent to read its configuration from Waldur.

### Improvements

- **Renewal pricing**: A renewal's limit change is priced by what is already paid for, and a prepaid renewal is priced at the limits the order applies. The renewal review shows the charge for the rest of the current term as its own line. When the old end date has passed, the new end date is counted from today.
- **Change estimates**: A new `estimate_change` management command estimates the cost of a change by simulating the next invoice.
- **Personal access tokens**: Every user can use personal access tokens while `PAT_ENABLED` is on. While it is off, only flagged users can, and the UI follows the same rule.
- **Site agent**: Offerings are checked against consistency rules that span several plugins. The STOMP message contracts are now published as AsyncAPI. Marketplace resources expose the customer abbreviation, and the plugin catalogue is refreshed. In the integration settings, agent secrets for blocks the offering does not configure are shown separately.
- **Resource API keys**: Gaps in the key lifecycle are closed. After an offering is saved, the API keys' models are updated in a background task.
- **Authentication**: The Identity Bridge matches an existing user by civil number before creating a new one. OIDC client credentials are now sent the way the identity provider's discovery document asks.
- **Interface polish**:
  - The table pager is hidden when a single page holds up to ten results.
  - Badge labels stay on one line.
  - The Markdown editor is styled for dark mode.
  - The header search is shown as an icon only.
  - Estonian translations are corrected.
  - Unused icon weights are removed from the build.
  - The map location search library is upgraded.
- Metrics show when an adopted metric last received data, and provider user lists include first and last names.

### Bug Fixes

- **Security**: Waldur now takes the client address only from the trusted proxy, and refuses requests ("fails closed") when no trusted proxy is configured. `MCP_OAUTH_TRUSTED_PROXY_COUNT` is replaced by `TRUSTED_PROXY_COUNT` in Helm and Docker Compose.
- **Security**: The login-failed and logout-failed pages now show messages chosen from a code sent by the backend, never text from the URL. Call descriptions are rendered through the shared sanitizer.
- **Security**: YAML aliases are refused in offering imports, and chat tool arguments are validated against their schema.
- Expired resources stay paused until their termination succeeds, and termination is retried daily. The grace-period banner now says resources are paused.
- A finished order can no longer be set to erred, and a terminated resource stays terminated. Set-erred requests without an error message or traceback are accepted.
- OpenPortal invitation emails are deferred until the project is active.
- Structure import and export keep the proposal slug, submission date and round state.
- Price fields in offering and order estimate responses now use the types the API schema declares. End-date help texts no longer call the date inclusive.
- Waldur no longer logs spurious warnings for HEAD response bodies, site agent retrieve requests and open ticket statuses.

### Core Component Activity

- **Waldur Mastermind**: [54 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.5-rc.4...8.1.5-rc.5) - offering templates, new option types, Kubernetes egress rules, renewal pricing, per-user features, trusted-proxy hardening, module boundary enforcement.
- **Waldur Homeport**: [32 commits](https://github.com/waldur/waldur-homeport/compare/8.1.5-rc.4...8.1.5-rc.5) - UI for offering templates, new option types, Kubernetes egress rules, feature rules and micro-apps, login announcements, renewal cost breakdown, public IP search.
- **Waldur Helm**: [3 commits](https://github.com/waldur/waldur-helm/compare/8.1.5-rc.4...8.1.5-rc.5) - replaced `MCP_OAUTH_TRUSTED_PROXY_COUNT` with `TRUSTED_PROXY_COUNT`, RabbitMQ 4.4.1.
- **Waldur Docker Compose**: [4 commits](https://github.com/waldur/waldur-docker-compose/compare/8.1.5-rc.4...8.1.5-rc.5) - removed the outdated SLURM service overlay, updated the trusted-proxy and personal access token docs, RabbitMQ 4.4.1.

---

## 8.1.5-rc.4 - 2026-11-23

### Highlights

This release makes Arrow billing safer. Each license-month is now billed only once, issued invoices are never changed, and operators can preview billing changes before applying them. Site-agent offerings can now be configured in Waldur: the agent configuration is checked against the plugin catalogue, a dedicated token wizard creates the agent's credentials, and the agent downloads its full configuration from Waldur. Call managers get Excel exports, can message reviewers, and receive the reasons reviewers give when they send back accepted reviews. Operators can now set how long events are kept.

### What's New

- **Site agent configuration in Waldur**: Service providers can edit a site-agent offering's agent configuration in the offering editor, and Waldur checks it against the plugin catalogue. The agent can download its complete configuration as JSON. A new permission controls who can change where an agent connects and what it runs.
- **Agent token wizard**: The personal access token dialog is now a wizard with a site-agent template. Owners of a service provider organization are offered the agent token directly, and agents can run with a narrowly scoped permission for managing their offering's agent.
- **Arrow billing changes wizard**: Staff can preview Arrow invoice changes before applying them. The consumption cleanup now runs from a scoped wizard with a preview. Staff can also see an Arrow resource's invoice items from the Resources tab.
- **Offering order flow diagram**: An offering's Actions menu now shows its order flow as a swimlane diagram. The order start date is now respected on every ordering path.
- **Increase-only component limits**: Service providers can mark a component's limit as increase-only, which stops customers from lowering it after ordering.
- **Feedback survey wizard**: Surveys and their questions are now created in a single wizard.
- **Category structure editing**: Staff can edit category sections and attributes from the Categories admin page, and changes made through the API no longer lose data.
- **Call management**: Call managers can export proposals and reviews as Excel workbooks and message the reviewers of selected proposals. Reviewers can give a reason when they send back an accepted review, and the call's managers are notified.
- **Event retention**: Events older than a configurable retention period are deleted automatically. The period can be set in Helm and Docker Compose; leaving it empty or 0 keeps events forever. The user data access log cleanup now also runs on a schedule.
- **Connecting AI clients**: The Connected apps tab shows how to connect an AI client, and MCP server URLs are now available in public settings.
- **AI inference app**: A new AI inference micro-app has been added.

### Improvements

- Staff can accept an invitation on behalf of a verified user whose email address differs from the invited one.
- Resource API keys are now revealed with a POST request, and a personal access token that carries the reveal permission can reveal them.
- Offering user management now shows the SSH port for SCIM login nodes.
- OpenStack tenant orders now accept zero limits for cores, RAM and storage.
- A usage reporter that has not sent data recently no longer shows as disconnected.
- Project metrics hide resources and projects the user cannot see, and show an empty state instead of "Not found".
- The previous month's invoices stay open for 2 hours by default. Per-user usage reports follow the same rule as other usage for past months.
- The Arrow Resources tab only shows mapped offerings, has a license column, and explains consumption history. Force import is limited to resources of mapped offerings.
- Accessibility and display improvements: icon tooltips can be reached with the keyboard, dates are formatted in a single app locale, and the theme switch is back in the account menu.
- Debian and Alpine security updates are applied on top of the base images. The Helm chart pins the postgres-minio and uvk-everypay images.

### Bug Fixes

- Fixed Arrow billing overcharges, exposure of the Arrow API key and linked licenses that were not synced. Historical consumption now uses the Arrow license, and adjustment items are named after the month they correct.
- Fixed editing Arrow customer mappings, and fixed search, filters and error messages in the Arrow admin pages.
- Volumes of an imported OpenStack instance now get the state of the matching OpenStack volume.
- Terminated resources are now counted over the same usage period as active ones.
- A call's event feed is hidden from its reviewers and panel members.
- An existing privileged account pushed to the Identity Bridge by a non-staff caller is returned unchanged.
- Clearing a field in an update dialog now sends an empty value. Invoice items without an offering component show their own name.

### Core Component Activity

- **Waldur Mastermind**: [43 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.5-rc.3...8.1.5-rc.4) - Arrow billing fixes and preview, site agent configuration and token template, call management features, event retention
- **Waldur Homeport**: [36 commits](https://github.com/waldur/waldur-homeport/compare/8.1.5-rc.3...8.1.5-rc.4) - Arrow admin wizards, agent configuration editor, token wizard, order flow diagram, feedback survey wizard, accessibility improvements
- **Waldur Helm**: [4 commits](https://github.com/waldur/waldur-helm/compare/8.1.5-rc.3...8.1.5-rc.4) - Event retention setting, invoice grace period default, pinned postgres-minio and uvk-everypay images
- **Waldur Docker Compose**: [1 commit](https://github.com/waldur/waldur-docker-compose/compare/8.1.5-rc.3...8.1.5-rc.4) - Event retention setting

---

## 8.1.5-rc.3 - 2026-11-19

### Highlights

AI clients can now connect to Waldur through MCP with OAuth sign-in. Users approve each client on a consent page and can revoke it later from their profile. The AI assistant can search the Waldur documentation, chart costs, show its reasoning as it works, and suggest quick prompts that fit the user's role and data. Call managers get tracked discussions on workflow steps and more control over proposals and reviews. Award handling in OpenPortal now keeps credit, usage and project details correct when an award moves between projects.

### What's New

- **MCP access for AI clients**: MCP clients can sign in with OAuth after the user approves them on a new consent page. Users can see and revoke connected apps from their profile, and OAuth clients only get read-only tools. The MCP server handles CORS itself and limits how long its database queries can run. Helm and Docker Compose deployments get an optional MCP service with locked-down container settings.
- **Documentation search in the AI assistant**: The assistant can search the bundled Waldur documentation, filtered by the user's role and the site's configuration. It tells users when a feature they ask about is turned off on their site and links to the docs pages for the matching release. The search is also available over REST, and staff can turn it off with `DOCS_SEARCH_ENABLED`.
- **AI assistant cost charts**: The assistant can draw an organization's or project's monthly costs and credits as a chart, for users who are allowed to see costs.
- **AI assistant quick prompts**: The suggestions on an empty thread now come from the backend. They depend on the user's tools, the site's configuration and the user's own data, such as paused resources, pending reviews or draft proposals.
- **Visible model reasoning**: The AI assistant shows the model's reasoning as it streams, summarised in one status line. Reasoning tags are removed from answers given to anonymous visitors.
- **S3 bucket browser**: S3 storage resources have a new Buckets tab where users can browse, create and manage buckets and objects. The tab also shows instructions for connecting an S3 client.
- **Discussions on workflow steps**: Call managers can give a workflow step a tracked Matrix discussion, and the people involved can open it from the proposal and review pages.
- **More call settings**: A call can require a minimum number of supporting documents and can set the description of projects created from accepted proposals. Call managers can also create reviewer assignment batches from a CSV file of proposal IDs and reviewer emails.
- **Dark-theme login logo**: The new `LOGIN_LOGO_DARK` setting sets the logo shown on the login page in dark mode.
- **Metrics breakdowns**: A metric figure can now be broken down by several attributes at once.
- **Project date filters**: Projects can be filtered by start and end date, active period and grace period.

### Improvements

- **Reviewer workflow**: When a proposal is decided, its open reviews and assignments are closed. A reviewer who leaves a call's reviewer pool has their pending assignments closed too. In protected rounds, reviewers see only their own reviews, and star scores appear only for submitted reviews.
- **Award handling in OpenPortal**: Credit, total usage and storage reports now cover only the current award, across every project the award was attached to. Award updates apply to live projects, and only allocation increases are held for review. Membership rules for awards are now also enforced when the team is changed locally.
- **OpenPortal administration**: Users can set their own OpenPortal short name. The Managed projects list has search and working column sorting. Usage reports still render when a name mapping is missing.
- **Terms of service**: Activating a new version of an offering's terms of service deactivates the active one, and the dialog warns about this before you confirm.
- **Drawers**: Drawers can be resized by dragging their edge, and the AI assistant drawer can be docked beside the page.
- **Page layout**: Page content now adapts to the page's width instead of the window's.
- **AI assistant settings**: The settings page is now split into tabs by topic.
- **Settings audit**: Changes to settings are now recorded in the system log.
- **Checklist progress**: Checklist completion now counts only the questions shown for the given answers.
- **HPC software**: The HPC workspace and the AI assistant offer only software that runs on the selected partition. Software catalogs that offerings use are no longer removed by retention cleanup.
- **Background jobs**: Background syncs no longer run for inactive service settings or terminated tenants.
- **Performance**: User lists and the SLURM periodic sync now run fewer database queries.
- **Interface consistency**: Many screens now use standard tables and property lists, including plan details, change limits, order components, accounting months, the version history dialog and the HPC Insights tabs.

### Bug Fixes

- Values that look like spreadsheet formulas are now neutralized in CSV and clipboard exports, and names are escaped in chart tooltips.
- A component limit of zero is now billed and enforced as zero.
- The end date of a project can now be changed while the project is in its grace period, and end dates count to the last usable day.
- Organization owners who are not staff can use bulk VM start, stop and restart again.
- A sign-in with an invalid or already used OIDC state now goes to the login-failed page.
- Delegated AI assistant sessions are only offered tools they are allowed to run.
- Offering pages now open even when no plugin matches the offering type.
- Plain-text notification emails no longer contain runs of blank lines.
- Excel exports stay readable when text contains control characters.

### Deployment

- **Helm**: The chart fixes autoscaling (HPA), backup secrets and trusted-proxy settings for production deployments. Bundled PostgreSQL is updated to 17.12, RabbitMQ to 4.3.8, tuwunel to v1.9.4 and LiveKit to v1.13.11.
- **Docker Compose**: Keycloak is updated to 26.8.2 for security fixes, and its health check is fixed. Docker logs are now rotated for every container. `DOCKER_GROUP_ID` replaces the old advice to make the Docker socket world-writable (`chmod 666`). Caddy now passes Waldur only the client address it resolves from trusted proxies. The README has new guidance for production setups.

### Core Component Activity

- **Waldur Mastermind**: [94 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.5-rc.2...8.1.5-rc.3) - MCP OAuth access, AI assistant documentation search, cost charts and quick prompts, S3 bucket browser API, proposal workflow features, and OpenPortal award fixes
- **Waldur Homeport**: [80 commits](https://github.com/waldur/waldur-homeport/compare/8.1.5-rc.2...8.1.5-rc.3) - MCP consent and connected apps pages, S3 Buckets tab, workflow step discussions, resizable and dockable drawers, export escaping, and UI consistency work
- **Waldur Helm**: [4 commits](https://github.com/waldur/waldur-helm/compare/8.1.5-rc.2...8.1.5-rc.3) - MCP deployment, production fixes and updated bundled services
- **Waldur Docker Compose**: [32 commits](https://github.com/waldur/waldur-docker-compose/compare/8.1.5-rc.2...8.1.5-rc.3) - Optional MCP service, Keycloak security update, log rotation, and production setup guidance

---

## 8.1.5-rc.2 - 2026-11-13

### Highlights

This release focuses on account and platform security. Waldur now asks users to confirm their identity before sensitive account changes, and it locks individual accounts after repeated failed password sign-ins instead of blocking a whole network address. Content-Security-Policy headers now cover API responses, Waldur's own HTML pages, the homeport image and proxy error pages in both Helm and Docker Compose deployments. Credit top-ups are also safer to retry, and OIDC identity providers can map validated ID-token claims to user profile attributes.

### What's New

- Users are asked to re-authenticate before changing token lifetime, email address, passkeys or personal access tokens, and before widening the networks a personal access token may be used from. The portal shows a dialog explaining why the confirmation is needed.
- Validated OIDC ID-token claims can now be mapped to user attributes. The identity provider forms explain where each claim comes from and warn when an email claim is unverified.
- Revealing a shared resource API key now requires a dedicated permission, and access tokens can no longer reveal one. In the portal, the Reveal button is disabled for roles without that permission.
- Credit top-ups are idempotent, so a retried request is not applied twice, and each top-up records the channel it came through.

### Improvements

- After repeated failed password sign-ins, Waldur now locks the affected account rather than the whole source address.
- Content-Security-Policy is now sent on every API response, on Waldur's own HTML pages and on error responses from gunicorn and the web shell. The homeport image ships a complete policy that Helm and Docker Compose deployments now use. Proxy error pages also carry a policy, and Docker Compose closes connections for unknown hosts.
- The customer billing feature is renamed to `customer.show_invoices_with_vat` in the backend, portal and Helm chart. Docker Compose no longer ships the unused homeport `config.template.json`.
- The Invoices page now requires the invoice list permission.
- Resource-ending emails now follow the offering's reminder schedule.
- Project digest emails respect the project's digest notification switch, and the portal warns when a test digest email was not sent.
- Token scopes now apply when users file end date and limit change requests.
- Demo users now sign in through the demo identity provider, and the demo user list is removed from the login page. Demo preset loads keep Waldur's links to Matrix accounts and rooms, and demo support users also get the deployment's staff password.
- The Request API key dialog now makes choosing a project key an explicit step.
- Onboarding application details and the user's Identity Bridge tab are now shown as key/value sections. Provider calls get their own state column and a sectioned expanded row.
- Shared CPU builds in software catalogs are named after the machine they were built for.
- The hardcoded default for the AI assistant model has been removed.
- Settings documentation and management commands are now named after the settings store.
- Several table and layout fixes: paged tables keep their height so pagination stays in place, the selection bar sits beside the table search, and the refresh button stays on the resource name line.

### Bug Fixes

- Fixed number inputs that could not be typed into, hid validation errors or dropped decimals.
- Fixed a crash on public service provider pages when no provider record exists.
- Termination dates are now formatted consistently in every resource list.
- The chat icon's unread dot now counts live encrypted messages, and header notification dots no longer blink.
- Long login button labels now wrap instead of overflowing the button.
- Inline controls stay transparent in an unavailable offering's view.
- The submit button for editing an offering partition is now labelled Save.

### Core Component Activity

- **Waldur Mastermind**: [21 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.5-rc.1...8.1.5-rc.2) - Step-up re-authentication, per-account sign-in lockout, Content-Security-Policy coverage, OIDC claim mapping, API key reveal permission and idempotent credit top-ups.
- **Waldur Homeport**: [47 commits](https://github.com/waldur/waldur-homeport/compare/8.1.5-rc.1...8.1.5-rc.2) - Re-authentication dialog, Content-Security-Policy in the image, identity provider claim guidance, invoice permission gating, number input fixes, the table moved into a shared package and continued Tailwind migration.
- **Waldur Helm**: [3 commits](https://github.com/waldur/waldur-helm/compare/8.1.5-rc.1...8.1.5-rc.2) - Content-Security-Policy taken from the homeport image and added to proxy error pages, plus the renamed billing feature mapping.
- **Waldur Docker Compose**: [3 commits](https://github.com/waldur/waldur-docker-compose/compare/8.1.5-rc.1...8.1.5-rc.2) - Content-Security-Policy on all responses, unknown hosts closed and the unused homeport config template removed.

---

## 8.1.5-rc.1 - 2026-11-11

### Highlights

Calls for proposals now run on configurable workflows. Call managers can start a call from a ready-made template, check the workflow before opening the call, and choose what guards an automatic allocation decision. Administrators can now preview and load demo presets from the administration area. The API pauses while a preset loads, and settings the deployment owns are kept. This release also tightens access control across proposals, OpenStack networking and sign-in, and table filters now offer only values that have matching rows.

### What's New

- Calls for proposals run on configurable workflows, with a library of call templates, workflow validation and an award response step that can be added right after the allocation decision.
- Call managers can choose what guards an automatic allocation decision, including relying on the provider to fulfil each order.
- A call can set its own logo and a template for naming the projects and resources its accepted proposals create; applicants see a preview of the name.
- A call-managing organisation can limit how many active proposals an applicant may hold with it at once.
- The server now renders the proposal PDF and includes only what each reader may read.
- Administrators can preview and load demo presets from the administration area, and the login page offers quick login as demo users. Presets load in the background while the API is paused, and settings the deployment owns survive a reload.
- Operators turn demo presets on with a deployment setting, which can also add their own presets, an overlay and a staff password (Helm `waldur.demoPresets`, Docker Compose preset mounts).
- Service providers get a page listing the API keys of all their offerings, and API key descriptions can now be viewed and edited.
- List endpoints return filter facets, so filters on resources, orders, offerings, proposals, reviews and support tickets offer only values that have matching rows.
- A new provider calls micro-app covers requests, demand, proposals and awards, including purchase-order awards. A feature flag lists a deployment's micro-apps in the quick shortcuts menu.
- A billing mode feature flag switches the invoice, cost and price screens between accounting and billing mode.
- Resource details can show usage and limits for the whole order period.
- Waldur can email a configured address when a new release is available, and emails reviewers when an onboarding justification is submitted.
- MCP gains an OAuth consent bridge API, serves the chat tool registry with the caller's own permissions, and now uses the official MCP SDK.
- Matrix chat in Waldur shows mentions, an unread count and notification levels, and posts the welcome and role notice only once members have joined.
- Administration settings show which values the deployment manages.

### Improvements

- Call organisers can read the reviewer profiles of the pools they manage, shown in expanded team and pool rows. Call managers can list the team of a project that their call's award created.
- Proposal screens show files attached to step answers as named download links, show what an extension asks for and what an approved extension carried out or skipped, and keep a provider's post-award work separate from award orders.
- Resource requests are checked against the offering's components when they are made, not at allocation.
- A plan already used by resources can be renamed and described while keeping its billing period. Offering and service provider managers can see the plans of their offerings.
- Batch-terminating instances now asks about volumes and floating IPs, pending consumer order actions moved into a menu, and "Access resource" is now the main action in the resource header.
- The AI assistant's offering discovery shares documentation and support links, and names the unmet requirement when a search finds nothing.
- The user management API timeout is configurable, including through Helm and Docker Compose.
- The reviewer registry moved to Support › User management, and feedback surveys moved to Support › Communication.
- The frontend no longer uses Bootstrap. Tables, dialogs, form fields and stat cards now share common components, with consistent control heights, button widths and card hover states, and custom brand colours now darken correctly on hover and press.
- Gunicorn was upgraded to 26.2.0, and the mastermind image is now built in two stages. The unused SLURM `PRIVATE_KEY_PATH` setting and SSH key mounts were removed from mastermind, Helm and Docker Compose.

### Security and Access Control

- Event messages escape the values put into them and fill placeholders only from the event's context, never from text that users write.
- SAML2 logout requests must now be signed by the session's identity provider.
- Waldur no longer finds an account by an email address its user set themselves, either at sign-in or in SCIM matching.
- In OpenStack, personal access tokens are now held to their bindings when creating ports, setting router gateways and checking network ownership. Ports, instances and router interfaces can no longer be placed on networks shared only as external, and private volume types are shown only to those who may use them.
- Edited pending orders are now checked the same way as at creation, and checklist answers can no longer point to a stored file uploaded elsewhere.
- Proposal data is narrower:
  - A call's reviewer pool is visible only to those who manage its review.
  - Only a bid's own reviewer can change or withdraw it.
  - Statistics of a call-managing organisation are visible only to those who may read its reports.
  - Offering dependents are visible only to those who may change the offering.
  - Every remaining endpoint now declares who may call it.
- When an impersonating user triggers a policy evaluation, the impersonator is recorded where only staff and support can read it.
- oauthlib was upgraded to 4.0.1 for GHSA-3jp2-3mrg-2vxc.

### Bug Fixes

- Prepaid renewals are now invoiced at their quoted price.
- Offering import now reads fractional prices given as numbers exactly.
- Resource write-back actions now save only their own fields.
- The stale-resource reminder now skips resources younger than its window.
- OpenStack port and router sync now logs the real error and imports Neutron ports with empty fields. Offering pulls now log when the remote Waldur is unreachable.
- The invoice item consumptions action and the proposal checklist-template route, which could only fail, were removed.
- Fixed the following frontend problems:
  - The login error alert layout was broken.
  - The typed confirmation for RabbitMQ "delete all" and "purge all" was not accepted.
  - The one-project-manager check did not refresh after a team change.
  - Tables lost their density after the move to shared components.

### Core Component Activity

- **Waldur Mastermind**: [80 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.4...8.1.5-rc.1) - configurable call workflows and templates, demo preset loading, filter facets, a provider API key list, MCP OAuth consent, and broad access-control hardening.
- **Waldur Homeport**: [100 commits](https://github.com/waldur/waldur-homeport/compare/8.1.4...8.1.5-rc.1) - call workflow screens, demo preset administration, faceted table filters, the provider calls micro-app, a billing mode switch, Matrix chat notifications, and the move away from Bootstrap.
- **Waldur Helm**: [3 commits](https://github.com/waldur/waldur-helm/compare/8.1.4...8.1.5-rc.1) - `waldur.demoPresets` values, a configurable user management API timeout, and removal of the unused SSH key values and mounts.
- **Waldur Docker Compose**: [6 commits](https://github.com/waldur/waldur-docker-compose/compare/8.1.4...8.1.5-rc.1) - demo preset mounts and settings, the user management API timeout variable, and removal of the unused SSH key mounts.

---

## 8.1.4 - 2026-11-06

### Highlights

This release adds spending limits per period (day, week, month, quarter, year and all-time) on usage-based resources and on individual API keys. It also adds an HPC workspace built on FirecREST v2, and new tools for billing and cost policies: credit lots, EU VAT, and explanations of why a cost policy fires. A broad security review now records who may call each API endpoint and holds personal access tokens to their scopes and bindings. Calls to remote Waldur and order callback URLs are now protected against requests to internal addresses. The portal finished moving off Bootstrap onto the shared Waldur UI component library.

### What's New

- **Spending limits**: providers choose which periods customers may cap on a usage-based component, including an all-time limit that never resets. Customers set limits when ordering or later with "Change spending limits", and the Usage tab shows used against limit, when each limit resets, and why access is paused.
- **API key limits**: each resource API key can carry its own limit per period, capped by the resource's limits. Keys can also have a description. Providers decide per offering whether keys can be limited and whether usage is reported per day. Project managers and administrators can now manage keys, and assignees can rotate their own.
- **HPC workspace (FirecREST v2)**: work with jobs, files, software, cluster insights, job performance and PDF job reports from the resource page. A read-only workspace is available for monitor-only offerings, and the AI assistant can submit HPC jobs and show their scripts.
- **Credit and billing**: organization credit is split into paid, granted and earned lots, which staff can top up and reclassify. EU VAT is calculated on invoices. Open invoices show estimated volume discounts and the upcoming affiliate fee, and invoice notifications can go to dedicated invoice email addresses.
- **Cost policy transparency**: cost policies show why they fire or wait and keep a version history. Credit-aware policies fire on cost after credit, and staff can pay earlier invoices from a project credit.
- **Feedback surveys**: staff can create surveys that customers see after login, and review responses in feedback logs.
- **MCP server**: a Model Context Protocol server with personal access token and OAuth authorization, and new chat tools for resources, projects, orders and invoices.
- **Event webhooks**: event consumers can deliver events to an HTTP webhook, managed from the PubSub admin page.
- **Matrix chat**: draft a support ticket from a chat thread, and use chat commands in the message box.
- **OpenStack**: a hard reboot action for instances, and instance and volume metrics read from Nova on a schedule. Servers and volumes created outside Waldur are imported during background syncs.
- **Site-wide roles**: a new global permission scope, and staff can assign roles to a user from the user's affiliations screen.
- **Admin offerings list**: act on several offerings at once (pause, move, set group).
- Table exports gain a JSON format and server-side PDF rendering, and long exports can be cancelled.
- The settings search in the top bar covers global settings and administration pages.

### Improvements

- **Access control**: every API route now records who may call it, and CI fails when a route records nothing. Many endpoints were tightened, including Rancher, VMware console, OpenStack networks, routers and ports, OpenPortal, support attachments, provider helpdesk, onboarding and the marketplace catalog.
- **Personal access tokens**: tokens without the staff or support scope act as the user without that role. Token bindings now apply to orders, credits, role checks, change-request reviews and service settings.
- **Authentication**: OIDC ID tokens are validated against the provider's keys (JWKS). SAML responses are verified only with keys from the identity provider's metadata. Identity provider tokens are stored encrypted and revoked on logout. Logout ends the session and revokes the API token.
- **Remote Waldur and callbacks**: internal addresses are refused, remote calls are limited in time and response size, and order callback URLs are checked before they are stored.
- **Settings**: django-constance is replaced by a built-in settings store. Settings the deployment applies from a file are locked in the admin, and the Helm chart now writes only the settings the operator sets.
- Staff can cap the API token lifetime that other users can choose, and can set another user's email directly.
- Proposals check offering options and resource templates, and calls can limit applicants to one resource template.
- The portal uses US English in its source strings and adds a generated British English (en-GB) locale.
- Branded boot splash, a route loading bar, more accessible components, and typed date entry in date pickers.
- Google Calendar integration has been removed.
- Helm: api, worker, beat and homeport can be scaled to zero. New documentation explains how to trust a private CA.

### Bug Fixes

- Snapshot deletion no longer calls Cinder for snapshots that were never created, and fails right away when OpenStack refuses it.
- Instance actions stop polling when Nova reports an error.
- Attached volumes are detached before they are extended when live resize is off.
- Celery workers recover from database connections the server dropped.
- An erred resource is now labelled "Erred" rather than "OK".
- Fixed landing page and proposal page crashes, bulk invites stalling on the same email across projects, and cookie consent reopening after it was accepted.

### Core Component Activity

- **Waldur Mastermind**: [319 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.3...8.1.4) - Spending limits, HPC workspace, credit lots, VAT, MCP server, in-house settings store and access-control hardening
- **Waldur Homeport**: [334 commits](https://github.com/waldur/waldur-homeport/compare/8.1.3...8.1.4) - UI for spending limits, the HPC workspace and credits; the move from Bootstrap to Waldur UI components; accessibility work
- **Waldur Helm**: [12 commits](https://github.com/waldur/waldur-helm/compare/8.1.3...8.1.4) - Chart writes only the settings the operator sets, can scale components to zero, and documents private CA trust
- **Waldur Docker Compose**: [7 commits](https://github.com/waldur/waldur-docker-compose/compare/8.1.3...8.1.4) - Maintenance updates only

### Resources

- [OpenAPI Schema](../API/waldur-openapi-schema-8.1.4.yaml)
- [API changes](https://api-docs.waldur.com/8.1.4/integrator-guide/APIs/api-changes/waldur-openapi-schema-8.1.4-diff/)

---







## 8.1.3 - 2026-10-13

### Highlights

This release makes team chat secure and quick to set up. Every Matrix room is now end-to-end encrypted, and calls are encrypted too. Helm and Docker Compose deployments configure chat automatically, and users can sign in to Matrix clients with single sign-on. Sign-in also gets stronger: users can log in with passkeys, and privileged accounts can be required to use them. Call managers get a full round lifecycle, awards that can differ from the request, and call export and import. Providers can now share user accounts, POSIX identities and project groups across all their offerings.

### What's New

- **Encrypted team chat**: Every Matrix room is created encrypted, and the chat drawer handles encryption, attachments and recovery keys, including keys made in Element. A Waldur bot in every room exports encrypted history and gives new members the room's earlier keys.
- **Chat messaging and calls**: Users can edit, delete and reply to messages. Calls are encrypted end to end, use call tokens issued by Waldur, and show who joined and when in the chat timeline.
- **Matrix setup and SSO**: Helm and Docker Compose now register the appservice, seed the settings and support token rotation, and can configure single sign-on for Matrix clients. Helm adds opt-in alert rules and a metrics ServiceMonitor, and the docs cover monitoring, backup, restore and capacity.
- **Passkeys**: Users can register passkeys and log in with them. Deployments can require passkeys for privileged accounts, and staff can revoke a user's passkeys if they give a reason.
- **Call and proposal management**:
  - Rounds have a lifecycle after the cut-off, and a round's results are published together.
  - The award can differ from what was requested, and decisions on hold can be reopened.
  - Unsubmitted drafts can carry over to the next round.
  - Call configuration can be exported and imported.
  - Proposals and reviews export as CSV, and a single proposal as PDF.
- **Proposal roles and visibility**: New proposal administrator role, a team that freezes after submission, eligibility rules set from the call UI, and notification rules per workflow step. Applicant identity is hidden from evaluators everywhere.
- **Provider accounts**: User accounts and POSIX identities are shared across a provider's offerings. Each project gets one POSIX group per provider, and offerings can inherit account settings from the provider. Providers can also preview what their account settings produce.
- **Billing**:
  - Plans have a billing mode, including prepaid, and one OpenStack offering can offer both a limit plan and a usage plan.
  - Invoice notification emails now include a PDF of the invoice.
  - Credit drawdown is recorded in a ledger, and credit-funded cost policies check the live credit balance.
- **Custom metrics**: Providers define metrics in a catalogue and send in data. Metrics roll up over time, can have goals and break down per resource, and show on project and offering pages.
- **Resource API keys**: Keys are managed one at a time: request, assign, cap, pause, resume and delete. Each key shows its usage and models.
- **Offering merge**: Staff can merge duplicate offerings with a wizard that previews which rows change, runs in the background and can be undone.
- **In-app changelog**: Admins get a changelog page, a footer badge for new releases and a banner for security releases.
- **Identity integrations**: SRAM pushes users and groups over SCIM. Organization roles can be assigned from OIDC claims, and SCIM users are matched to accounts by a configurable attribute.
- **Organization reporting**: Organization owners get reporting views, including a report by affiliated organization.
- **New languages**: Croatian, Macedonian and Albanian.

### Improvements

- **OpenStack**: IPv6 and dual-stack networking across subnets, routers, security groups, load balancers and floating IPs. Networks shared over RBAC by projects Waldur does not manage are shown, and you can choose the router for a new subnet or skip attaching one.
- **Support**:
  - The built-in service desk is now the default backend, with a configurable ticket key prefix.
  - Staff can open a support request on a user's behalf.
  - Authors can edit and delete their own comments.
  - Notification emails are threaded.
- **Offering options**:
  - Options can be shown only when another option has a given value.
  - Free-form values can be checked against a pattern, or required to be unique across resources.
  - Component limits can be derived from formulas.
- **Permissions**: Service provider managers can review orders and report usage. Organization readers get read access. Support users can read call data and settings, with secret values hidden.
- **Security hardening**: Secret Constance settings and offering secret options are encrypted at rest. Uploaded files can no longer run as pages, and credentials are masked in logs.
- **Deployment**:
  - Helm supports Gateway API alongside Ingress, and CloudPirates charts replace the Bitnami subcharts.
  - Helm and Compose both work on IPv6-only and dual-stack clusters.
  - Telemetry can be switched off when deploying.
  - Compose makes outgoing email configurable.
- **UI modernisation**: Menus, tabs, buttons, badges, selects and the date picker now use Tailwind and Radix components, with better keyboard and screen-reader accessibility throughout.
- **Removed integrations**: The Azure integration and the legacy SLURM plugin are gone. Existing Azure VMs are moved to the site agent.

### Bug Fixes

- OIDC users are now found by email regardless of letter case, and bearer token introspection no longer requires a DRF token.
- Fixed:
  - Celery task locks that were never released.
  - FreeIPA errors when a username is already taken.
  - Sentry log scrubbing that broke audit event inserts.
  - Software catalog cleanup deleting distinct EESSI versions.
- Fixed frontend crashes in the usage report dialog, the profile page and menu items rendered outside a menu, and broken file downloads after media permissions were tightened.

### Core Component Activity

- **Waldur Mastermind**: [568 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.2...8.1.3) - Encrypted Matrix chat with a bot, passkeys, call round lifecycle and awards, provider accounts and project groups, billing modes, custom metrics, OpenStack IPv6
- **Waldur Homeport**: [662 commits](https://github.com/waldur/waldur-homeport/compare/8.1.2...8.1.3) - Encrypted chat and calls, passkey UI, call management and provider account screens, changelog page, move to Tailwind/Radix and accessibility work
- **Waldur Helm**: [69 commits](https://github.com/waldur/waldur-helm/compare/8.1.2...8.1.3) - Matrix setup at deploy time with SSO and alerts, Gateway API, CloudPirates subcharts, IPv6/dual-stack, Matrix bot deployment
- **Waldur Docker Compose**: [139 commits](https://github.com/waldur/waldur-docker-compose/compare/8.1.2...8.1.3) - Automatic Matrix setup, SSO, call tokens from Waldur, Matrix operations docs, configurable email, web shell profile

### Resources

- [OpenAPI Schema](../API/waldur-openapi-schema-8.1.3.yaml)
- [API changes](https://api-docs.waldur.com/8.1.3/integrator-guide/APIs/api-changes/waldur-openapi-schema-8.1.3-diff/)

---


























## 8.1.1-rc.1 - 2026-08-17

### Highlights

This release candidate focuses on making OpenStack network port handling and role assignments behave predictably. Pinned IP addresses now actually take effect when ports are updated, failures to reclaim an address come with an explanation instead of an opaque error, and duplicate role assignment requests get a clear conflict response rather than silently proceeding. On the frontend, order approval and review screens are easier to work through, and the first groundwork for the new design system has landed.

### What's New

- Added a credit scenarios demo preset for the project dashboard, so credit history can be showcased with realistic data.
- Added a full-screen toggle to the confirmation drawer for reviewing pending consumer and provider orders in a larger view.

### Improvements

- Approve and reject dialogs for provider orders now clearly identify which order is being acted on.
- The Orders table hides low-signal columns by default, making the list easier to scan.
- Confirmation drawer rows stay on a single line, keeping long lists readable.
- Groundwork for the upcoming Tailwind/shadcn UI migration: shared design tokens and a first reusable button component, with no visible change to the current interface.
- Removed leftover configuration for the retired legacy SLURM plugin from the Helm chart.

### Bug Fixes

- A changed pinned IP address is now correctly applied when updating instance ports.
- Restored validation of the target tenant in OpenStack role assignments, and duplicate assignment requests now return a proper 409 conflict.
- When a port address cannot be reclaimed, the reason is now reported instead of a generic failure.

### Core Component Activity

- **Waldur Mastermind**: [4 commits](https://github.com/waldur/waldur-mastermind/compare/8.1.2...8.1.1-rc.1) - OpenStack port and RBAC fixes, plus a credit scenarios demo preset.
- **Waldur Homeport**: [4 commits](https://github.com/waldur/waldur-homeport/compare/8.1.2...8.1.1-rc.1) - Order review and approval usability work, and design system foundations.
- **Waldur Helm**: [1 commit](https://github.com/waldur/waldur-helm/compare/8.1.2...8.1.1-rc.1) - Dropped configuration for the removed legacy SLURM plugin.

---

## 8.1.2 - 2026-08-15

### Highlights

This release focuses on deployment configuration and operational tuning for both the Helm chart and Docker Compose distributions. Operators can now supply a field encryption key through standard deployment configuration, tailor the country list shown in the marketplace without rebuilding images, and tune mastermind memory behaviour from values or environment variables. API responses are now compressed at the ingress layer, and the Matrix chat networking and CSP settings have been corrected so voice messages and homeserver traffic work as expected.

### What's New

- Field encryption key (`FIELD_ENCRYPTION_KEY`) can now be configured for mastermind services in both the Helm chart and Docker Compose, so encrypted fields no longer require manual wiring.
- The list of countries offered in the marketplace can be customised directly from chart values, alongside the other whitelabeling options.
- New memory tuning knobs for mastermind — the gunicorn preload toggle and the Celery per-child memory ceiling — are exposed as chart values and Compose environment variables, letting operators recycle worker children before they grow too large.

### Improvements

- API and web responses are now compressed at the edge (Traefik middleware for Helm, Caddy for Docker Compose), reducing bandwidth use and improving load times on large payloads.
- Matrix and LiveKit network policies are now controlled by their own gate instead of the chart-wide `networkPolicy` switch, so chat networking can be managed independently; the behaviour is documented in the Matrix chat guide.
- The Prometheus metrics exporter now uses dedicated health check endpoints for its readiness and liveness probes.
- Prepared statements are disabled for psycopg3 connections, avoiding compatibility problems with connection poolers.

### Bug Fixes

- The ingress controller is now explicitly admitted by the Matrix homeserver and LiveKit JWT network policies, fixing blocked inbound traffic to Matrix chat.
- Voice messages in chat now play correctly — `blob:` media sources are permitted by the content security policy in both deployment methods.

### Core Component Activity

- **Waldur Helm**: [38 commits](https://github.com/waldur/waldur-helm/compare/8.0.9...8.1.2) - encryption key wiring, configurable country list, memory tuning values, network policy and ingress fixes.
- **Waldur Docker Compose**: [32 commits](https://github.com/waldur/waldur-docker-compose/compare/8.0.9...8.1.2) - encryption key passthrough, memory tuning environment knobs, and Caddy compression and CSP updates.

### Resources

- [OpenAPI Schema](../API/waldur-openapi-schema-8.1.2.yaml)
- [API changes](https://api-docs.waldur.com/8.1.2/integrator-guide/APIs/api-changes/waldur-openapi-schema-8.1.2-diff/)

---


## 8.1.0 - 2026-08-15

### Highlights

This release makes the marketplace far more controllable for providers and operators. Offerings can now be restricted to specific roles, gated behind IP allow-lists, and made available through calls for proposals, while a new multi-tenant provider helpdesk lets service providers run their own support desks with SLA tracking and ticket routing. Billing gains volume discounts, an affiliate credit ledger and per-project credit attribution, so organizations can finally see where their credit actually goes. Operators also get POSIX UID/GID pool management, rotatable resource API keys with encrypted storage, network-restricted personal access tokens, and a substantially faster, lighter backend.

### What's New

- Service providers can run their own multi-tenant helpdesk: configure a desk per organization, route or re-route tickets to the offering's provider, track SLA and escalations, manage canned responses and a support team, with a full ticket workspace in the web UI.
- Offerings can be restricted to specific user roles, hidden from users who cannot order them, and configured to skip consumer approval for chosen roles.
- Access to resources can be limited by IP subnet: organizations manage one scoped allow-list, providers set defaults per offering, and consumers can add per-resource subnets when the offering opts in.
- Marketplace offerings can now be requested through calls for proposals, with purchase-order requirements, requested subscription periods and cost previews carried through to the allocated resource.
- Resource API keys can be rotated and revealed with encrypted storage at rest, including an inference service view and playground for LLM offerings.
- Personal access tokens support network ACLs, so a token only works from approved subnets, with the changes recorded in the audit log.
- New billing capabilities: volume-based component discounts, an affiliate program with a credit ledger and fee accrual, and credit compensation attributed per project.
- POSIX UID/GID pools can be managed centrally and exposed through GLAuth, SCIM and offering user attributes, including per-project POSIX groups.
- Providers can define SLURM Quality-of-Service levels per offering and allow-list them per partition; users choose a QoS when ordering.
- Resource end dates can be requested and approved as a reviewable change request rather than edited directly, and terminated resources can be restored where the offering allows it.
- Resources can be paused or downscaled automatically when reported usage reaches a component limit.
- An AI assistant is now available to anonymous marketplace visitors, with full-text searchable conversation logs and a KPI dashboard for support staff.
- New scope-aware event pub/sub lets agents and integrations subscribe to exactly the events they are entitled to, with an experimental realtime UI that refreshes views on push.
- Organization-scoped custom roles let owners define and manage roles within their own organization.
- Dun & Bradstreet is available as a company registry backend for onboarding organizations in Nordic countries; Khmer is available as an interface language.

### Improvements

- Maintenance announcements can be extended, ended early or cancelled, start and complete automatically on schedule, remain editable while scheduled, and record overrun metrics.
- Call and proposal management was reworked: checklists per workflow step, technical assessments, conflict-of-interest confirmation, call-manager-driven step completion, and clearer read-only enforcement on archived calls.
- Usage reporting is more forgiving: prepaid components accept usage, corrections can be re-billed after invoice finalization, and mid-month reports resolve the right plan period instead of being skipped.
- Substantially reduced backend memory footprint and removed many N+1 queries across usage billing, cost policies, offering plans, user lists and site-agent tasks.
- Table improvements in the web UI: pinnable columns, filters and sorting on offering resources, filter state scoped per table, and a fix for a multi-second refresh hang.
- Sentry reporting now carries user context and API breadcrumbs, and events group by message instead of raw dictionaries; each deployment gets its own scheduled-job monitors.
- API responses are compressed at the ingress in both Helm and Docker Compose deployments, and a field encryption key is wired through both for encrypted API key storage.
- Numerous dependency upgrades to patch known CVEs across Python and JavaScript dependencies.

### Bug Fixes

- Credit consumption charts plotted net price rather than actual compensation, and the project credit dashboard was rebuilt around credit actually drawn.
- OpenStack fixes: leaked instance ports are now reclaimed, tenant-linked images survive a global image pull, admin-created ports get the right tenant project, port security cannot be disabled while address pairs are set, and a tenant creation race with dependent provisioning was resolved.
- Cost policies deducted credit twice from a policy's cost and reacted slowly when pausing resources; both are fixed, and gate evaluation now reads real invoice data.
- Project and offering descriptions exceeding the length limit returned a server error instead of a validation message.
- Concurrent token refresh no longer fails with an integrity error, and pre-existing accounts are adopted on OIDC login with an audit trail.
- Order forms dropped OpenStack tenant and instance option values on submit, and preselected fields even when the choice was ambiguous.
- Invitations are cancelled when a project is removed, expired invitations show proper details, and project-scoped invitations land on the project dashboard after joining.

### Core Component Activity

- **Waldur Mastermind**: [296 commits](https://github.com/waldur/waldur-mastermind/compare/8.0.9...8.1.0) - provider helpdesk, access subnets, POSIX ID pools, affiliates and volume discounts, proposal workflow engine, performance and memory work
- **Waldur Homeport**: [268 commits](https://github.com/waldur/waldur-homeport/compare/8.0.9...8.1.0) - helpdesk and AI assistant UIs, credit dashboards, call management redesign, table enhancements, extraction of shared packages
- **Waldur Helm**: [38 commits](https://github.com/waldur/waldur-helm/compare/8.0.9...8.1.2) - field encryption key wiring, API response compression, matrix network policies, memory tuning values
- **Waldur Docker Compose**: [32 commits](https://github.com/waldur/waldur-docker-compose/compare/8.0.9...8.1.2) - field encryption key, response compression, memory tuning environment knobs

### Resources

- [OpenAPI Schema](../API/waldur-openapi-schema-8.1.0.yaml)
- [API changes](https://api-docs.waldur.com/8.1.0/integrator-guide/APIs/api-changes/waldur-openapi-schema-8.1.0-diff/)

---






## 8.0.9 - 2026-06-21

### Highlights

This release brings real-time team collaboration to Waldur with an integrated Matrix-based chat — including in-browser voice/video calls — available across projects. It also adds SCIM 2.0 identity provisioning, a structured proposal evaluation workflow, and substantially deeper OpenStack network management (topology views, router gateway control, effective routes, and RBAC sharing). Operators gain finer access control through per-user personal access token gating and entity-scoped tokens, while a broad security pass hardens authentication, webhooks, and API endpoints. The frontend completed a large-scale migration to a modern form and data-fetching architecture for better reliability and performance.

### What's New

- **Team chat for projects** — A new Matrix-based chat lets project members message each other and start fullscreen voice/video calls directly in the browser, with file uploads, drafts, reactions, and message history export. Deployable via the Helm chart and as an optional Docker Compose add-on (LiveKit + Tuwunel homeserver).
- **SCIM 2.0 identity management** — Waldur can now act as a SCIM identity provider and pull users from external directories, enabling automated user lifecycle management with identity systems.
- **Proposal evaluation workflows** — Calls can define multi-step evaluation workflows with manual and automatic transitions, responsible roles, per-step configuration, and a visual status stepper for applicants and reviewers.
- **Offering groups** — Related offerings can be grouped together and managed from a dedicated provider tab.
- **Per-project order auto-approval** — Projects can be configured to automatically approve marketplace orders, with a clear notice surfaced at checkout.
- **Resource limit change requests** — Project members can request resource limit changes, with approval notifications and period-aware pricing shown in the UI.
- **OpenStack network tooling** — New tenant network topology diagram (exportable as PNG), router effective-routes view, external gateway management, inbound RBAC share visibility, per-instance config-drive control, and connectivity diagnostics for instances.
- **Likert and rich-text checklist questions**, plus support for file and multiple-file question types in checklists.
- **Personal access token controls** — Per-user gating of token usage and entity-scoped token bindings that restrict tokens to specific resources.
- **Quick impersonate** action from the global user search for staff.
- **Inference playground** — Chat directly with a resource's vLLM endpoint from the resource view.

### Improvements

- Marketplace orders can require a purchase order on update, and offering descriptions support inline image upload.
- OpenStack `set_quotas` now accepts network, subnet, port, floating-IP, and dynamic storage-type quotas; security group rules support custom IP protocol numbers.
- Resource and project teams gained soft-delete with audit fields, batch end-date actions, and a "sync remote team members" staff action.
- Site Agent diagnostics collection, offering-wide resource synchronization, and broker resilience/health-check tuning improve operational visibility.
- TypeScript SDK generation was centralized with stronger typing across modules, and the frontend migrated forms, tables, and data fetching to react-final-form and React Query for fewer regressions.
- Affiliation handling was redesigned with per-customer defaults and a mandatory-selection option.

### Bug Fixes

- Re-enabled CSRF protection on cookie-session authentication and blocked SSRF on OIDC discovery and webhook destinations; fixed an invoice-cost IDOR and restricted `/api/query/` to staff.
- Fixed OpenStack server-group operations against newer Nova APIs, floating-IP attach failures, and instance-creation race conditions.
- Corrected component usage permissions so authenticated users no longer see all usage data, and fixed total-usage and invoice-period calculations.
- Resolved numerous frontend crashes (floating-IP detach, contact panel, booking details, OIDC bootstrap) and client-side table pagination regressions.
- Hardened auto-deactivation of role-less users and added an admin override.

### Core Component Activity

- **Waldur Mastermind**: [265 commits](https://github.com/waldur/waldur-mastermind/compare/8.0.8...8.0.9) - Matrix chat, SCIM, proposal workflows, OpenStack networking, security hardening, and dependency upgrades.
- **Waldur Homeport**: [300 commits](https://github.com/waldur/waldur-homeport/compare/8.0.8...8.0.9) - Matrix chat UI, workflow steppers, OpenStack topology/routing views, and a large form/data-fetching architecture migration.
- **Waldur Helm**: [42 commits](https://github.com/waldur/waldur-helm/compare/8.0.8...8.0.9) - Matrix chat stack, Traefik ingress support, Bitnami-style extension hooks, and worker health-probe fixes.
- **Waldur Docker Compose**: [39 commits](https://github.com/waldur/waldur-docker-compose/compare/8.0.8...8.0.9) - Optional Matrix chat add-on with LiveKit calls and TURN relay.

### Resources

- [OpenAPI Schema](../API/waldur-openapi-schema-8.0.9.yaml)
- [API changes](https://api-docs.waldur.com/latest/integrator-guide/APIs/api-changes/waldur-openapi-schema-8.0.9-diff/)

---

## 8.0.8 - 2026-05-05

### Highlights

This release introduces resource-level project management through a new ResourceProject system that lets service providers organize and invite users to projects directly on resources, alongside a major expansion of the AI Assistant with an agentic loop, new tools for proposals and reviews, and a public service-discovery chatbot. OpenStack support gets significant upgrades — instance rescue/unrescue, full load balancer (LBaaS) management in the UI, hypervisor capacity tracking via the Placement API, and router gateway management. Operators benefit from usage-based billing for OpenStack offerings, monthly component usage reporting, project affiliations with external organizations, and a science domain registry, while extensive serialization and pagination fixes resolve Go SDK compatibility issues and report performance.

### What's New

- **Resource projects and unified permissions** — Service providers can now create projects under a resource, invite users with specific roles, and apply per-project resource limits. Backed by a unified permission system that consolidates resource user roles (mastermind + homeport).
- **AI Assistant agentic loop and expanded tools** — The AI assistant now runs an agentic loop with tools for marketplace search, proposal research, review workload management, and VM ordering. Includes user feedback collection, configurable system prompts, and a HomePort navigation block.
- **Anonymous service-discovery chatbot** — A new public-facing chatbot for HPC Service Hub helps unauthenticated visitors discover offerings and calls, with rate limiting and PII protections.
- **OpenStack instance rescue/unrescue** — Recover misconfigured instances by booting them from a rescue image without losing the original disk state. Available as a UI action.
- **OpenStack load balancer (LBaaS) management** — Full UI for creating and managing load balancers, listeners, pools, members, and health monitors, with floating IP attachment, security group rules on VIP ports, and algorithm validation against provider capabilities.
- **OpenStack router external gateway management** — New actions for setting and clearing external gateways and managing static routes from the UI.
- **Hypervisor capacity via Placement API** — OpenStack capacity tracking migrated to the Nova Placement API with a new per-instance allocations diagnostic endpoint, allocation-candidates pre-flight check, and a hypervisor summary tab on the tenant page.
- **Usage-based billing for OpenStack offerings** — Operators can now configure OpenStack offerings to bill by actual usage instead of upfront allocation [WAL-9841].
- **Monthly component usage reporting** — Aggregated monthly usage records per offering component, with a new reporting page for service providers showing usage trends [WAL-9823].
- **Project affiliations with external organizations** — Projects can now declare affiliations with external organizations, with admin UI and a project metadata editor [WAL-9846].
- **Science domain registry** — New ScienceDomain/ScienceSubDomain registry with admin UI, preset loading, and editable per-project assignment [HPCMP-476].
- **Custom project slug templates** — Customers and calls can now define project slug templates with live hint preview during project creation.
- **Resource grace period** — Offerings can opt into a grace period before resources are downscaled or terminated; surfaced as a warning bar on projects and a flag on resources [HPCMP-477].
- **Project lifecycle badges** — Projects show lifecycle state (active, ending soon, in grace period) in lists, cards, and resource flags.
- **GDPR-compliant address attribute on User** — User profiles now include an address field that can be exposed selectively via offering attribute config.
- **AI Assistant message feedback collection** — Users can rate assistant responses with a categorized feedback dialog [WAL-9486].
- **Reviewer invitation emails and rejection notifications** — Reviewers receive emails when added to a call pool; requesters and Puhuri portal contacts receive notifications when permission requests or allocations are rejected.
- **Cross-organization notification isolation** — Tests and behavior added to ensure notifications never leak across organization boundaries.
- **Restoring soft-deleted projects** — Project recovery action graduated out of feature flag and available to staff.
- **Order timestamps in error and output logs** — Orders now expose `error_updated_at` and `output_updated_at` for clearer troubleshooting [WAL-7982].
- **`SET_CONSUMER_ORDER_INFO` permission** — Consumer-side users can respond to provider information requests on orders with a dedicated permission [WAL-9872].
- **`ORDER.CREATE` permission** — Restricts order creation so customer readers cannot create orders.
- **Onboarding button on organization page** — Direct access to organization onboarding from the organization list.
- **Usage-based pagination across reports** — Server-side pagination added to offering cost reports, missing usage reports, and resources-by-offering tables for large dataset performance.

### Improvements

- Server-side pagination across reporting tables (offering costs, missing usage, resources-by-offering, usage monitoring) replaces client-side filtering for large datasets.
- Marketplace landing page gets new layouts (carousel, sidebar, classic) with category sidebar, hero section, and configurable card styles.
- AI Assistant drawer now supports expand/collapse, defers runtime mount until opened, and renders a richer resource list block with table data.
- Plan details popup correctly shows the prepaid subscription period and remaining duration; resource change-limits dialog now shows remaining prepaid period instead of annual price.
- Order summary and pending-confirmation drawer get UI polish: cleaner table headers, icon button consistency, hidden actions when empty, and avatar placeholder colors aligned with the design system.
- OpenStack Octavia load balancer sync skips when the service is not in the catalog and is now part of `TenantPullExecutor` [WAL-9387].
- Pending order tickets include prepaid total cost, slugs, and start/end dates in the description.
- Pending order ticket created automatically when an order enters pending state.
- Volume snapshot deletion cascades to delete the connected VM snapshot [WAL-9882].
- Hypervisor summary tab added to OpenStack tenant management view, with capacity charts [WAL-7929].
- Maintenance announcement template API now exposes `affected_offerings`.
- Remaining group invitation tokens are removed when project details dialog is cancelled.
- Resource end-date no longer enforces a 1-week minimum, giving operators full flexibility.
- AI Assistant content saved to the chat history now matches what was displayed in the UI [WAL-9848].
- AI Assistant for staff users can discuss generic, non-Waldur questions [WAL-9811].
- AI Assistant uses keyword-based intent classification to load only relevant tools per query [WAL-9845].
- Service provider chat offering filter correctly matches shared offerings [WAL-9799].
- TOS management UI rewritten for consistency, with a pending TOS consent widget on the user dashboard [WAL-9874, WAL-9877].
- Project slug template now applies when projects are created via API.
- Identity bridge selection allows first/last name as user attribute choices.
- Service desk request type management gets reorder validation and bulk activate/deactivate/delete actions.
- Provider project list now has an expandable team subtable for service providers [WAL-9844].
- Set consumer info action permission moved to the new `SET_CONSUMER_ORDER_INFO` permission [WAL-9872].
- Retry order button now respects permission checks [WAL-9880].
- Resource row actions correctly fetch project UUID for permission evaluation [WAL-9871].
- Project team Details action restricted to staff/support [WAL-9875].
- Apply action on calls table moved into the 3-dots dropdown for cleaner UX.
- Reporting charts use lighter color palettes; summary widgets get improved spacing.
- Pillow upgraded to 12.2.0 (CVE-2026-40192); lxml bumped to fix GHSA-vfmq-68hx-4jfw; dompurify upgraded to 3.4.0 (GHSA-39q2-94rc-95cp); xmldom upgraded to 0.8.13; Keycloak bumped to 26.6.1 (CVE-2026-4366, CVE-2026-4633); waldur-keycloak-mapper bumped to 1.4.0.
- Python runtime upgraded to 3.13 on Debian Bookworm; Docker image switched from Alpine to Debian slim for fastembed/onnxruntime support.
- Resource Add button hidden from users without `CREATE_ORDER` permission.

### Bug Fixes

- Numerous serializer fixes correct Go SDK unmarshal errors: `minimal_price`, plan prices, `get_quotas` return type, `NestedPriceEstimateSerializer`, `scope_name` field type, and `access_url` OpenAPI schema [PUHURI/SDK].
- Fix `IntegrityError` on OpenStack image pull when duplicates are hidden, with regression test.
- Fix N+1 queries in marketplace component usage list endpoint and avoid `M2M JOIN + DISTINCT` on offering-users endpoint [PUHURI-PORTALS-P52, Q1P].
- Fix `PlanComponent.DoesNotExist` crash in `set_limits` for TOTAL limit components.
- Fix quarterly SLURM policies broken by `0226` `limit_period` backfill, with repair migration [WAL-9907].
- Fix prepaid field validation to allow null values on non-prepaid components [WAL-9908].
- Fix volume discount applied to duration-multiplied quantity (frontend threshold check also corrected for prepaid components).
- Fix prepaid duration calculation to use order `start_date`.
- Fix `CourseAccount` serializer crash on null project dates.
- Fix `user_has_consent=false` filter incorrectly excluding offerings with no consent records.
- Fix `IntegrityError` and `InvalidCursorName` crash in `sync_allocation_limits` and SLURM periodic settings sync OOM.
- Fix deactivated users unable to log in via OIDC with pending invitation; group invitations no longer blocked by `OIDC_BLOCK_CREATION_OF_UNINVITED_USERS`.
- Fix `UniqueViolation` in constance key rename migration.
- Fix `verify_ssl` not being passed to `OctaviaClient` connection [WAL-9388].
- Fix user filter incorrectly including users with revoked project/organization roles.
- Fix maintenance announcement `affected_offerings` missing from API response.
- Fix scientific notation display in plan price editing.
- Fix tool-call follow-up path crash and silent content drop in AI Assistant streamer.
- Fix XSS vulnerabilities across markdown/HTML rendering components.
- Fix dropdown pagination in cost policy, credit, issue project/resource, and move-to-project autocompletes [HPCMP-471].
- Fix credit usage dialog showing wrong project name and incorrect filter.
- Fix estimated total price value in plan section.
- Fix permission request rejection notification to use full name as sender [WAL-9906].
- Fix `set_as_erred` action exposure for orders in UI [WAL-9648].

### Core Component Activity

- **Waldur Mastermind**: [184 commits](https://github.com/waldur/waldur-mastermind/compare/8.0.7...8.0.8) - Resource projects, AI assistant tools, OpenStack rescue/Placement API/LBaaS, usage-based billing, science domains, affiliated organizations, Python 3.13 upgrade.
- **Waldur Homeport**: [160 commits](https://github.com/waldur/waldur-homeport/compare/8.0.7...8.0.8) - Resource projects UI, OpenStack LBaaS frontend, AI assistant agentic loop, marketplace layouts, server-side pagination for reports, `useManagedMutation` refactor, extensive UI polish.
- **Waldur Helm**: [15 commits](https://github.com/waldur/waldur-helm/compare/8.0.7...8.0.8) - Pull secret added to cleanup cronjob; release candidate version bumps.
- **Waldur Docker Compose**: [16 commits](https://github.com/waldur/waldur-docker-compose/compare/8.0.7...8.0.8) - Keycloak 26.6.1 (CVE fixes), waldur-keycloak-mapper 1.4.0, release candidate bumps.

### Resources

- [OpenAPI Schema](../API/waldur-openapi-schema-8.0.8.yaml)
- [API changes](https://api-docs.waldur.com/latest/integrator-guide/APIs/api-changes/waldur-openapi-schema-8.0.8-diff/)

---

## 8.0.7 - 2026-04-09

### Highlights

This release introduces Personal Access Tokens (PATs) for programmatic API access, upfront billing with prepaid components, and a fully redesigned reporting and analytics module. Policy enforcement is now more reliable with credit-aware evaluation, debounced month-boundary triggers, and clear attribution of automated actions. The AI Assistant gained VM creation capabilities, role-based access control, OpenAI API compatibility, and improved streaming reliability.

### What's New

- **Personal Access Tokens (PATs)**: Users can now create, rotate, and revoke personal access tokens for programmatic API access, with a dedicated management UI and admin overview.
- **Upfront billing and prepaid components**: Offerings can now use upfront billing with configurable prepaid durations, renewal constraints, and volume discount display in the order form.
- **Project end date change requests**: Project members can request end date modifications through a formal approval workflow with notifications for approvals and rejections.
- **AI Assistant VM creation**: The built-in AI Assistant can now create virtual machines through a guided multi-step flow with offering selection, inline streaming of tool results, and rendered UI blocks.
- **AI Assistant RBAC and customization**: AI Assistant access can now be restricted by role, its name and organization are customizable, and it includes a disclosure statement for users.
- **Reporting and analytics overhaul**: The reporting module has been completely redesigned with a new layout, toggleable report screens, chart export capabilities, proposal analytics, and user demographics dashboards.
- **Quota usage notifications**: Automated email notifications are now sent when resource quota usage reaches 75% and 100%.
- **Batch project operations**: Staff users can now batch-move and batch-delete projects, and batch-activate or batch-deactivate users.
- **Bulk article code updates**: Staff users can find and replace article codes across offerings through a guided wizard.
- **Identity bridge allowed-fields endpoint**: A new API endpoint exposes which identity bridge fields are available, and these fields are now shown on the user's own profile.

### Improvements

- **Cost policy enhancements**: Policies now account for available project/customer credits, include affected resource counts, debounce at month boundaries to prevent false triggers, and track actions with reversion history and event scopes.
- **OpenStack improvements**: Load balancer management now uses the OpenStack SDK (Octavia), port security can be toggled during instance creation, fixed IPs are supported in port updates, and Nova microversion 2.47 is used for reliable flavor data.
- **Marketplace filters and API**: Added resource attribute filters, slug filters on all slug-based endpoints, robot account search filters, and `created_before`/`modified_before` date filters.
- **Offering and resource management**: Offerings now support helpdesk and documentation URLs, extensions lists on software packages, state counters for resource/user distribution, and a provider description field. Billing mode switching is generalized for all offering types.
- **Grace period visibility**: Grace period information is now displayed in project cards, resource lists, resource details, and organization settings.
- **User management**: Added deactivation reason tracking, gender field now uses string values, and OIDC claim parsing includes normalization. Staff can add deactivated users to teams.
- **Proposal system**: Reviewers and proposal creators receive deadline approach notifications, staff can override COI blocks and reviewer invitations, and proposal analytics are available in reporting.
- **SCIM and site agent sync**: SCIM sync now triggers on resource and user state transitions and offering endpoint changes. Site agent message deduplication can be bypassed for user-triggered updates.
- **Notifications default to disabled**: All notifications are now disabled by default and must be explicitly enabled.
- **Marketplace layout customization**: Admins can configure marketplace card style and layout mode, and select login page visual layouts through a preview selector.
- **Rebranded eduTEAMS to MyAccessID** in the authentication UI.
- **E2E testing migrated from Cypress to Playwright**.

### Bug Fixes

- Fixed price estimate fields returning numbers instead of strings.
- Fixed renewal cost calculation not accounting for component factors.
- Fixed ComponentUsage duplicates caused by plan period mismatches.
- Fixed limit usage calculation consistency between panel display and policy enforcement.
- Fixed credit deduction and policy evaluation race conditions.
- Fixed policy actions bypassing Django signals, breaking STOMP notifications.
- Fixed STOMP circuit breaker never recovering from OPEN state.
- Fixed user deactivation sync for course accounts and inactive users.
- Fixed internal comment flag not synced from Jira REST API.
- Fixed N+1 queries on users, course accounts, and service provider users endpoints.
- Fixed offering user creation race conditions and Gunicorn worker timeouts.
- Fixed offering user usernames cleared on plugin options update.
- Fixed duplicate key errors during structure import with existing offering users.
- Fixed AI Assistant persisting full message instead of partial on stop and mid-stream disconnects.
- Fixed resource panel showing stale usage when limit_usage is zero.
- Fixed marketplace sidebar filter synchronization issues.
- Fixed URLs with trailing slashes causing 404 errors.

### Security

- Bumped Django to address GHSA-5mf9-h53q-7mhq.
- Bumped cryptography 46.0.6 to 46.0.7 to fix GHSA-p423-j2cm-9vmq.
- Added osv-scanner dependency vulnerability scanning to CI pipelines.
- Escaped user input in GLauth TOML config to prevent parse errors.
- Added validation that security groups cannot be used with port security disabled.

### Core Component Activity

- **Waldur Mastermind**: [216 commits](https://github.com/waldur/waldur-mastermind/compare/8.0.6...8.0.7) - PATs, upfront billing, policy improvements, AI Assistant enhancements, quota notifications, project end date requests, OpenStack SDK migration
- **Waldur Homeport**: [180 commits](https://github.com/waldur/waldur-homeport/compare/8.0.6...8.0.7) - PAT management UI, prepaid billing forms, reporting overhaul, project end date requests, AI Assistant VM creation, Playwright migration
- **Waldur Helm**: [31 commits](https://github.com/waldur/waldur-helm/compare/8.0.6...8.0.7) - Configurable proxy buffer size, whitelabeling image pull secret, version bumps
- **Waldur Docker Compose**: [28 commits](https://github.com/waldur/waldur-docker-compose/compare/8.0.6...8.0.7) - Keycloak upgrade with optional profile, removed deprecated FirecREST config, version bumps

### Resources

- [OpenAPI Schema](../API/waldur-openapi-schema-8.0.7.yaml)
- [API changes](https://api-docs.waldur.com/latest/integrator-guide/APIs/api-changes/waldur-openapi-schema-8.0.7-diff/)

---

## 8.0.6 - 2026-03-06

### Highlights

This release delivers major API performance improvements by fixing numerous N+1 query issues across key endpoints, significantly reducing response times for large deployments. OpenStack gains Load Balancer as a Service (LBaaS) support and Application Credentials authentication, while the AI Assistant is hardened with sensitive data detection and injection prevention. Operators also get new feature flags for fine-grained UI visibility control and improved billing credit handling.

### What's New

- **OpenStack Load Balancer as a Service (LBaaS).** Backend support for managing load balancers via the OpenStack Octavia API.
- **OpenStack Application Credentials authentication.** Operators can now connect OpenStack services using application credentials instead of username/password.
- **OpenStack instances reporting page.** Staff users can view aggregate statistics and details for all OpenStack instances from a dedicated reporting page.
- **AI Assistant sensitive data detection.** Chat input is now scanned for PII, credentials, and injection attempts before being sent to the AI model, with warnings displayed to users.
- **GPU architecture fields for software catalogs and partitions.** Software targets and offering partitions now track GPU architectures, with filtering support in the UI.
- **Software catalog: multiple parent packages.** Software extensions can now be linked to multiple parent packages instead of just one.
- **Staff user creation and password management.** Staff users can now create and edit user accounts with password management through a step-by-step wizard.
- **SLURM policy force-period-reset.** Staff can manually trigger a period reset for SLURM usage policies via a new API action.
- **SSH key change notifications.** Optionally create support tickets when users add or remove SSH keys, configurable via Constance settings.
- **SSH key type restrictions.** Operators can restrict which SSH key types (RSA, ED25519, etc.) are accepted, with the UI showing restrictions before import.
- **Feature flags for UI visibility.** New toggles to conceal audit logs from end users, hide resource metadata, and restrict marketplace access to staff.
- **Quarterly usage aggregation.** Resource usage can now be aggregated by quarter in addition to monthly and total periods.
- **Table growth monitoring UI.** Administrators can view database table growth trends and trigger manual samples from a new settings page.
- **Visual login layout selector.** Administrators can preview and select login page layouts from a visual picker in settings.
- **Offering user auto-deletion option.** New plugin option to automatically delete offering users when they are removed, with sync restoration support.
- **Identity management improvements.** ISD managers can create agent identities without offering users, and identity managers can list offering users scoped by ISD overlap.

### Improvements

- **Extensive N+1 query fixes.** Resolved N+1 queries on project list, project list_users, customer projects, robot accounts, service provider project_permissions, component usage, marketplace orders, and stats endpoints.
- **Django upgraded to 6.0.2.** The backend framework has been updated from Django 5.2 to 6.0.2.
- **Structured logging migration.** Mastermind now uses structlog for consistent JSON-formatted logs across API, Celery, and Django request loggers.
- **Bulk course account creation moved to background tasks.** Large CSV uploads no longer time out — processing happens asynchronously.
- **Token refresh DB load reduced.** An adaptive debounce interval prevents excessive database writes during token refreshes.
- **Migration squashing.** 60 migration steps consolidated across 5 apps, speeding up fresh database setup and CI runs.
- **Locale-aware number formatting.** Usage and quota displays now format numbers according to the user's locale.
- **Footer redesign.** Application footer links have been consolidated and redesigned for better organization.
- **Table toolbar alignment.** Search, filters, and action buttons are now consistently aligned in table toolbars.
- **Filter migration to generator.** Multiple batches of hand-written table filters replaced with auto-generated versions for consistency.
- **Offering managers can set order states.** Expanding self-service capabilities for service providers.
- **Invitation text extended to 2000 characters.** Longer custom messages can now be included in invitations.
- **Marketplace resource pull action exposed.** Users can now trigger resource sync from the UI for OpenStack instances, tenants, and volumes.
- **Helm chart supports image digest pulling.** Deployments can now pin images by digest for reproducibility.
- **Dependencies bumped** to address known security vulnerabilities in both Python and npm packages.

### Bug Fixes

- Fixed expired project credits not being zeroed and excluded from linear consumption calculations.
- Fixed duplicate role creation when group invitations are auto-approved.
- Fixed 500 error when `X-Forwarded-For` header contains a hostname instead of an IP address.
- Fixed invalid auth state handling during social authentication flows.
- Fixed resource duplication check incorrectly preventing all resource creation in remote marketplace.
- Fixed corrupt NULL constance values crashing the settings endpoint.
- Fixed GLAuth uidnumber generation to be scoped per offering instead of globally.
- Fixed synchronous subtask call in SLURM policy evaluation causing Celery issues.
- Fixed order unlink AttributeError by relocating `get_order_scopes` to the log module.
- Fixed Atlassian support backend TypeError in `pull_request_types`.
- Fixed image name parsing/grouping and increased flavor page size in instance deployment.
- Fixed resource component quota display showing incorrect units and layout.
- Fixed order details showing pricing when billing info is concealed.
- Fixed stale "No association" warning after auto-approved group invitation.
- Fixed various translation issues across Estonian, Lithuanian, and German locales.

### Core Component Activity

- **Waldur Mastermind**: [92 commits](https://github.com/waldur/waldur-mastermind/compare/8.0.5...8.0.6) - LBaaS backend, N+1 fixes, AI assistant hardening, Django 6.0, structured logging, SLURM policy reset, SSH key management
- **Waldur Homeport**: [56 commits](https://github.com/waldur/waldur-homeport/compare/8.0.5...8.0.6) - OpenStack reporting page, user management wizard, sensitive data detection UI, filter generator migration, footer redesign, feature flag support
- **Waldur Helm**: [9 commits](https://github.com/waldur/waldur-helm/compare/8.0.5...8.0.6) - Docker image digest support, helm-unittest migration
- **Waldur Docker Compose**: [4 commits](https://github.com/waldur/waldur-docker-compose/compare/8.0.5...8.0.6) - Maintenance updates only

### Resources

- [OpenAPI Schema](../API/waldur-openapi-schema-8.0.6.yaml)
- [API changes](https://api-docs.waldur.com/latest/integrator-guide/APIs/api-changes/waldur-openapi-schema-8.0.6-diff/)

---

## 8.0.5 - 2026-02-23

This release strengthens AI Assistant security with prompt injection detection, introduces a hypervisor placement map for OpenStack instances, and adds configurable resource naming patterns for offerings. Operators benefit from several reliability fixes addressing webhook race conditions, Keycloak migration conflicts on upgrades, and billing calculation accuracy for total-period limits.

### What's New

- **Prompt injection detection for AI Assistant.** Incoming messages are now scanned against configurable regex patterns and scored for injection risk. Flagged messages are logged with severity and categories, and administrators can review detection events in the support logs.
- **Hypervisor placement map.** OpenStack tenant instance lists now include a visual placement map showing VM-to-hypervisor distribution, with batch action support for selecting multiple instances.
- **Configurable resource naming patterns.** Offering managers can define naming patterns for the suggest-name endpoint, and suggested names now use hyphens instead of underscores for consistency.
- **Cost breakdown dialog.** Project dashboards now include a detailed cost breakdown dialog showing per-resource rates and usage for the current billing period.
- **Font family selection in branding.** Administrators can choose a custom font family in the theme settings to match organizational branding.
- **Bulk user usage submission.** A new API endpoint allows submitting usage data for multiple users in a single request.
- **OpenStack cloud demo preset.** A new demo preset is available for quickly bootstrapping an OpenStack cloud offering with backend model support.

### Improvements

- Constance settings now support generic enum and multi-select field types in both the backend API and the administration UI.
- Table filter components across the frontend have been migrated to auto-generated components based on the OpenAPI specification, improving consistency and reducing manual maintenance.
- Resource action options are now sorted alphabetically by label.
- Branding configuration modals have been adjusted to a more appropriate size.
- Question mapping fields are now required when configuring onboarding checklists.
- Resource component usage rendering has been refined with clearer limit-period display logic.
- MQTT protocol support has been removed from the Helm chart RabbitMQ configuration, simplifying the messaging setup.

### Bug Fixes

- Fixed EESSI software catalog versions being incorrectly mixed across different catalogs.
- Fixed a webhook dispatch race condition in the event emit handler that could cause missed or duplicate notifications.
- Fixed Keycloak migration conflicts that caused `InconsistentMigrationHistory` errors on databases upgraded from older releases, and made the initial migration idempotent.
- Fixed AI Assistant returning HTTP 400 errors when regenerating or editing responses with chat storage disabled.
- Fixed billing calculation for TOTAL limit period resources that was incorrectly multiplied by the number of days.
- Fixed N+1 query performance issues in course accounts and support comments endpoints.
- Fixed pricing information showing in organization and project cards when the organization has cost display disabled.
- Added missing Lithuanian translations for order metadata labels.
- Fixed remote eduteams configuration and HAproxy redirect annotation in the Helm chart.

### Core Component Activity

- **Waldur Mastermind**: [23 commits](https://github.com/waldur/waldur-mastermind/compare/8.0.4...8.0.5) - injection detection, configurable naming patterns, billing fixes, migration safety improvements.
- **Waldur Homeport**: [24 commits](https://github.com/waldur/waldur-homeport/compare/8.0.4...8.0.5) - placement map, cost breakdown UI, filter generation migration, branding improvements.
- **Waldur Helm**: [3 commits](https://github.com/waldur/waldur-helm/compare/8.0.4...8.0.5) - MQTT removal, eduteams and HAproxy fixes.

### Resources

- [OpenAPI Schema](https://raw.githubusercontent.com/waldur/api-docs/main/docs/API/waldur-openapi-schema-8.0.5.yaml)
- [API changes](https://api-docs.waldur.com/latest/integrator-guide/APIs/api-changes/waldur-openapi-schema-8.0.5-diff/)

---

## 8.0.4 - 2026-02-19

This release introduces Keycloak-based user role management for marketplace offerings, full OpenStack server group policy support, and a new system for auto-generating UI table filters from the OpenAPI schema. Several reliability fixes address invoice proration, resource state transitions, and mobile UI regressions.

### What's New

- **Keycloak user role management.** A new `waldur_keycloak` plugin enables service providers to manage Keycloak group memberships directly from offering settings, including importing remote groups, assigning memberships, and sending notification emails. The frontend provides a full management UI with bulk actions.
- **OpenStack server group policies.** All OpenStack server group policies (affinity, anti-affinity, soft variants) are now supported. Users can create server groups and assign instances to them during deployment via a new scheduling step.
- **AI assistant chat logs.** Support staff can now view AI assistant conversation logs in the support view, with expandable rows showing full chat history. Chat context retrieval has been moved server-side for better reliability.
- **OpenAPI-driven filter generation.** Table filters can now be auto-generated from the OpenAPI specification, ensuring frontend filters stay in sync with backend query parameters. Several list views have been migrated to this approach.
- **User profile completeness tracking.** Service providers can now filter offering users by profile attribute completeness and see field-level warnings. End users see a banner on resource pages when their profile is incomplete.

### Improvements

- **Django upgraded from 4.2 to 5.2.** The backend framework has been updated to the latest LTS release.
- **MQTT protocol support removed.** Message delivery now uses STOMP exclusively, simplifying RabbitMQ configuration across Helm and Docker Compose deployments.
- **Configurable UI font family.** Administrators can now select the portal font via a new `FONT_FAMILY` setting.
- **Sidebar "Match theme" style option.** A new sidebar appearance option automatically matches the current theme colors.
- **Onboarding setup view redesigned.** The admin onboarding question management interface has been refreshed with improved layout.
- **Permission deletion by type.** User affiliation actions now support bulk and row-level permission removal based on permission type.
- **Software package API filters.** New `name_exact` and `is_extension` filters added for more precise software package lookups.
- **OpenAPI schema quality improvements.** View names and operation IDs are now exposed on UUID/URL filter fields, optional request bodies are marked correctly for SDK generators, and a naming collision detector prevents Go SDK build failures.
- **Resource limit validation.** The `update_limits` endpoint now validates min/max bounds before accepting changes.
- **Auto-create default VM/Volume categories.** OpenStack resource import automatically creates marketplace categories when they do not exist.
- **Disclaimer area reordered.** The footer disclaimer now shows text before the logo with increased spacing.
- **Removed unused SITE_LOGO setting.** The deprecated constance setting has been cleaned up from backend and frontend.
- **Header cleanup.** Removed duplicate page title and extra search input from the navigation header.
- **Updated Lithuanian translation** for the sign-in label.

### Bug Fixes

- Fixed `MultipleObjectsReturned` error in usage reporting caused by duplicate `ComponentUsage` records, including a migration to deduplicate existing data.
- Fixed resources getting stuck in "Updating" state after a successful plan switch.
- Fixed quarterly limit change invoice quantity proration calculating incorrect amounts.
- Fixed `Customer.get_owners` raising `AttributeError` and deduplicated usage policy notifications.
- Fixed OpenStack instance image name not being detected during resource pull.
- Fixed mobile table filters not opening the sidebar drawer due to a missing context action.
- Fixed pricing information being visible when billing info is configured to be concealed.
- Fixed `null` `date_created` in the offering revision backfill migration.
- Fixed remote eduteams configuration and HAProxy redirect annotation in Helm charts.
- Fixed docker-logger permission denied error on `docker.sock` in Docker Compose setup.

### Core Component Activity

- **Waldur Mastermind**: [38 commits](https://github.com/waldur/waldur-mastermind/compare/8.0.3...8.0.4) - Keycloak plugin, Django 5.2 upgrade, OpenAPI improvements, billing and state fixes
- **Waldur Homeport**: [24 commits](https://github.com/waldur/waldur-homeport/compare/8.0.3...8.0.4) - Keycloak UI, server groups UI, filter generation, profile completeness, mobile fix
- **Waldur Helm**: [3 commits](https://github.com/waldur/waldur-helm/compare/8.0.3...8.0.4) - MQTT removal, eduteams and HAProxy fixes
- **Waldur Docker Compose**: [3 commits](https://github.com/waldur/waldur-docker-compose/compare/8.0.3...8.0.4) - MQTT removal, docker-logger fix

### Resources

- [OpenAPI Schema](https://raw.githubusercontent.com/waldur/api-docs/main/docs/API/waldur-openapi-schema-8.0.4.yaml)
- [API changes](https://api-docs.waldur.com/latest/integrator-guide/APIs/api-changes/waldur-openapi-schema-8.0.4-diff/)

---

## 8.0.3 - 2026-02-15

This release introduces two-way messaging between providers and consumers on pending orders, a new Identity Bridge API for push-based user attribute synchronization, and a system logs view for administrators. Multiple N+1 query fixes significantly improve API performance on key endpoints, and new feature toggles give operators finer control over marketplace visibility and offering lifecycle management.

### What's New

- **Two-way provider-consumer messaging on pending orders.** Providers and consumers can now exchange messages while an order is pending review, with email notifications for both sides. This allows clarifying order details without rejecting and re-submitting.
- **Identity Bridge API.** A new push-based API enables external identity services to synchronize user profile attributes (organization, registry code) into Waldur without polling.
- **System logs view.** Administrators can now view and filter recent Mastermind system logs directly from the admin panel and support view.
- **Order rejection comments.** When rejecting an order, both providers and consumers can now include a reason, which is shown in the order details.
- **Provider approval with option modification.** Service providers can review and modify resource options when approving an order via a dedicated approval dialog.
- **Renewal cost breakdown.** The resource renewal flow now shows a detailed cost estimate via a new `estimate_renewal` API endpoint before the user confirms.
- **Offering-level backend_id validation rules.** Operators can configure regex-based validation patterns for backend IDs on a per-offering basis.
- **Configurable disclaimer area.** A new footer disclaimer area can display a custom logo and text, controlled via feature toggle and branding settings.
- **Group invitation custom text.** Group invitations now support a custom welcome message, and the creator is hidden on public invitation pages.

### Improvements

- **Service provider offering lifecycle controls.** New configuration options allow operators to gate offering activation, pausing, and archival to service providers via feature flags, including restricting deletion of offerings with active resources.
- **Organization visibility controls.** New feature toggles allow hiding organization-level information from project-level members and disabling the marketplace UI for end users.
- **Permission-aware resource actions.** Frontend resource actions (terminate, change plan, change limits, etc.) are now hidden from users who lack the required permissions, with improved tooltips explaining why actions are unavailable.
- **OIDC email-based failover matching.** When the primary OIDC identifier is missing, Waldur can fall back to email-based user matching.
- **Organization registry code on user profile.** User profiles now include an organization registry code field, synced from identity providers and exposed in the Order API.
- **Duplicate invitation detection.** The invitation form now warns creators when a duplicate invitation already exists for the same email.
- **Onboarding checklist setup.** Administrators have an improved onboarding question management interface with predefined templates and better filtering.
- **Customer detail data scoped to visible projects.** Customer API responses now only include projects visible to the requesting user, and GDPR name filtering now covers all name fields.
- **Service providers can set resource state to OK** to manually recover resources, and SLURM policies are re-evaluated when limits increase on downscaled resources.
- **eduTEAMS refresh token rotation moved to Celery Beat** for improved reliability as a periodic task.
- **Removed legacy django-admin-tools** and django-fluent-dashboard dependencies.
- **Cache-based background task locking** replaces equality-check deduplication for improved reliability.
- **Billing info concealment** now respected in change limits, change plan, and renewal dialogs.
- **Helm chart improvements.** Added secret support for kubeconfig and DataCite password, stomp ingress whitelist configuration, and invoice finalization grace period setting.
- **Lithuanian translations updated** across user profile, invitations, terms of service, and organization fields.

### Bug Fixes

- Fixed N+1 query issues on public offerings, service provider, usage task, and users list endpoints by adding caching and optimized prefetching.
- Fixed cost policy being bypassed for the first resource allocation.
- Fixed Arrow vendor offering mapping serializer not accepting UUIDs, with updated frontend to match.
- Fixed login redirect failing when the auth token is expired.
- Fixed infinite re-render crash when opening drawers on the Resources tab.
- Fixed offering filter not syncing correctly to the URL.
- Fixed pricing display for daily-billed offerings showing incorrect amounts.
- Fixed fractional values being rounded in resource component usage display.
- Fixed ECharts crash when chart container is null after component unmount.
- Fixed FreeIPA existing key handling and UVK ingress path type in Helm chart.

### Core Component Activity

- **Waldur Mastermind**: [59 commits](https://github.com/waldur/waldur-mastermind/compare/8.0.2...8.0.3) - Provider-consumer messaging, Identity Bridge API, system logs, N+1 fixes, offering lifecycle controls
- **Waldur Homeport**: [70 commits](https://github.com/waldur/waldur-homeport/compare/8.0.2...8.0.3) - Messaging UI, system logs view, rejection comments, permission-aware actions, billing display fixes
- **Waldur Helm**: [10 commits](https://github.com/waldur/waldur-helm/compare/8.0.2...8.0.3) - Secret support for kubeconfig and DataCite, FreeIPA fix, invoice finalization grace period
- **Waldur Docker Compose**: [1 commit](https://github.com/waldur/waldur-docker-compose/compare/8.0.2...8.0.3) - Maintenance updates only

### Resources

- [OpenAPI Schema](https://raw.githubusercontent.com/waldur/api-docs/main/docs/API/waldur-openapi-schema-8.0.3.yaml)
- [API changes](https://api-docs.waldur.com/latest/integrator-guide/APIs/api-changes/waldur-openapi-schema-8.0.3-diff/)

---

## 8.0.2 - 2026-02-05

### Highlights

This release introduces an invoice finalization grace period, giving operators a configurable window to adjust invoices before they become final. Marketplace offering owners can now disable specific resource actions per offering, providing fine-grained control over what end users can do. OpenStack infrastructure discovery and software catalog management have been significantly improved with new admin tooling and a guided setup wizard.

### What's New

- **Invoice finalization grace period.** Invoices now enter a "pending finalization" state before becoming final, allowing operators a configurable window to make adjustments. Usage updates on already-finalized invoices are now properly rejected.
- **Disableable resource actions per offering.** Offering owners can now selectively disable specific resource actions (e.g., terminate, change limits, move, synchronize, report usage, and more). Only staff users can modify these settings.
- **OpenStack infrastructure discovery.** A new discovery wizard helps operators configure OpenStack offerings by auto-detecting available infrastructure, including external network support with dedicated models and API endpoints.
- **AI assistant chat session management.** Backend support for logging, persisting, and managing AI assistant chat sessions, including role-based access control and automatic cleanup.
- **Software catalog administration.** New admin UI for managing software catalogs with discovery capabilities, plus management commands for exporting, importing, and cleaning up software catalog structures. Catalog loading is now safer with improved validation.
- **Project move permissions expanded.** Organization owners in both the source and target organizations can now move projects between them.
- **Separate customer contact update permission.** A new `CUSTOMER_CONTACT_UPDATE` permission allows delegating contact information management without granting broader customer editing rights.
- **Event logs for deleted verifications.** Verification deletion events are now logged for audit trail purposes.

### Improvements

- **Version history API reliability.** Fixed empty results for newly created objects and backfilled initial version history entries for existing resources.
- **SCIM entitlements refactored** to use offering user usernames, improving compatibility with identity providers.
- **Customer list filtering** extended with additional filter options.
- **Registration method** is now exposed in the offering serializer by default.
- **Resource options validation** now checks for pending orders before allowing updates.

### Bug Fixes

- Fixed SLURM QoS not updating correctly when downscaling allocations, with improved policy warning display when the site agent queue is misconfigured.
- Fixed N+1 query performance issue on the marketplace orders list endpoint.
- Fixed quarterly and annual billing limit changes creating duplicate invoice items.
- Fixed invoice generation for annual billing periods.
- Fixed TypeError when saving date values in offering plugin_options.
- Fixed nullable partition field in software catalog serializer for SDK compatibility.
- Fixed undefined variable exception in OpenStack backend.
- Added debounce to global search to prevent rate limit errors on fast typing.
- Fixed AI assistant token usage column showing in user list when the feature is disabled.
- Fixed select field rendering in offering edit panel.
- Fixed confirmation dialog input type for onboarding justification actions.
- Fixed invitation translation strings.

### Core Component Activity

- **Waldur Mastermind**: [30 commits](https://github.com/waldur/waldur-mastermind/compare/8.0.1...8.0.2) - Invoice grace period, disableable actions, OpenStack discovery, AI chat management, software catalog tooling, billing and permission fixes.
- **Waldur Homeport**: [17 commits](https://github.com/waldur/waldur-homeport/compare/8.0.1...8.0.2) - Disableable actions UI, invoice state support, OpenStack discovery wizard, software catalog admin UI, search and rendering fixes.
- **Waldur Helm**: [2 commits](https://github.com/waldur/waldur-helm/compare/8.0.1...8.0.2) - Maintenance updates and CI fix for homeport tag setting.
- **Waldur Docker Compose**: [1 commit](https://github.com/waldur/waldur-docker-compose/compare/8.0.1...8.0.2) - Maintenance updates only.

### Resources

- [OpenAPI Schema](https://raw.githubusercontent.com/waldur/api-docs/main/docs/API/waldur-openapi-schema-8.0.2.yaml)
- [API changes](https://api-docs.waldur.com/latest/integrator-guide/APIs/api-changes/waldur-openapi-schema-8.0.2-diff/)

---

## 8.0.1 - 2026-02-03

### Highlights

Waldur 8.0.1 is a major release that introduces Arrow accounting integration for automated license and consumption billing, a comprehensive analytics and reporting suite covering orders, users, provisioning, and resource geography, and a revamped SLURM policy management experience with visual previews and execution logging. Operators gain new tools for database growth monitoring, OIDC identity provider discovery, SCIM user synchronization, and event subscription queues for real-time integrations.

### What's New

- **Arrow accounting integration.** New module for syncing resources, consumption records, and billing data from Arrow, with a full management dashboard including customer mappings, vendor offering mappings, and import wizards.
- **Analytics and reporting suite.** Added reporting pages for orders, user demographics, provisioning statistics, resource geography, usage trends, usage by organization type, project classification, offering costs, maintenance operations, and provider-level analytics.
- **SLURM policy visualization and logging.** SLURM usage policies now include a visual preview, execution log viewer, status summary, and on-demand policy evaluation from the offering management page.
- **OIDC discovery.** Administrators can now configure identity providers via OpenID Connect discovery, with a guided wizard that auto-discovers endpoints and claim mappings.
- **SCIM synchronization.** Initial support for synchronizing user data to external systems via the SCIM protocol.
- **Event subscription queues.** New SubscriptionQueue model enables external systems to subscribe to Waldur events and consume them via a pull-based API.
- **Resource version history.** Resources now track changes via django-reversion, with a timeline UI showing diffs between versions.
- **Offering tag management.** Offerings can be tagged and filtered by tags across the marketplace, with a dedicated admin interface for managing tags.
- **Database table growth monitoring.** New scheduled task tracks table sizes over time with configurable alerts when growth exceeds thresholds, visible in the administration panel.
- **AI assistant usage accounting.** Token consumption by the AI assistant is now tracked per user with configurable quotas, plus an LLM validation management command for quality assurance.
- **Storage folder manager.** Initial skeleton for a new storage folder manager offering option type.
- **Project digest notifications.** Project members can now receive periodic digest emails summarizing team activity, resource usage, and upcoming end dates.

### Improvements

- **Extended user profile attributes.** Users now have fields for country of residence, eduPerson assurance level, nationality, and affiliations parsed from AAI attributes. Administrators can define mandatory profile attributes that users must complete before accessing the platform.
- **Offering visibility modes.** Marketplace offerings can be configured with visibility modes to control which users can see them.
- **Cross-field validators for offering options.** Marketplace offering options now support greater-than, greater-than-or-equal, less-than, and less-than-or-equal validators with cross-field references.
- **Editable pending orders.** Users with approval permissions can now update limits, attributes, and start date on pending orders.
- **Subscription renewal minimum set to 12 months.** The minimum extension period for allocation renewals has been increased from 1 to 12 months.
- **Staff-only set_erred and set_ok actions.** Staff users can now manually transition resources and routers to erred or OK states for troubleshooting.
- **Conditional checklist questions.** Onboarding checklists now support conditional question logic based on previous answers.
- **Support users can manage announcements.** The admin announcements feature is now accessible to support-role users.
- **OpenStack duplicate image handling.** When duplicate image names are retrieved from OpenStack, only the most recently created image is used.
- **Service providers can update OpenStack quotas.** OpenStack tenant quotas can now be updated by the service provider role.
- **Offering pricing tab toggle.** A new feature flag allows hiding the pricing tab on offerings.
- **Unified wizard components.** Wizard dialogs across the application now share a consistent step indicator and layout.
- **Improved pending invitations display.** The user dashboard shows invitations in a more compact format with expiry badges.
- **Onboarding address fetching.** Estonian and Austrian business registry validation now automatically fetches company address data.
- **Improved translations.** Updated localization files for 23 languages.

### Bug Fixes

- Fixed a TransitionNotAllowed error when saving an OfferingUser in DELETED state.
- Fixed RabbitMQ host resolution in the Docker Compose init script that was overwriting pre-set host values.
- Fixed OpenStack network and subnet creation to use non-bulk API calls for better compatibility.
- Fixed group invitation token handling during OAuth login flow.
- Fixed one-time component price calculation returning incorrect values for zero quotas.
- Fixed marketplace script pull and options handler in Kubernetes mode.
- Fixed a 500 error when requesting specific fields via the API.
- Fixed anonymous user filtering by organization in the marketplace.
- Fixed missing pagination on the support page offering users list.
- Fixed the Enter key triggering form submission in search filter bars.
- Fixed the edit end date dialog sizing when many resources are affected.
- Normalized country codes to uppercase when parsing schacPersonalUniqueID attributes.

### Core Component Activity

- **Waldur Mastermind**: [98 commits](https://github.com/waldur/waldur-mastermind/compare/7.9.8...8.0.1) - Arrow integration, SLURM policy overhaul, extended user attributes, reporting endpoints, OIDC discovery, SCIM sync, event subscription queues, resource history API, offering tags, DB growth monitoring
- **Waldur Homeport**: [83 commits](https://github.com/waldur/waldur-homeport/compare/7.9.8...8.0.1) - Arrow management dashboard, comprehensive reporting suite, SLURM policy visualization, OIDC discovery wizard, version history UI, offering tags UI, user profile rework, wizard unification
- **Waldur Helm**: [2 commits](https://github.com/waldur/waldur-helm/compare/7.9.8...8.0.1) - maintenance updates only
- **Waldur Docker Compose**: [2 commits](https://github.com/waldur/waldur-docker-compose/compare/7.9.8...8.0.1) - maintenance updates only

### Resources

- [OpenAPI Schema](https://raw.githubusercontent.com/waldur/api-docs/main/docs/API/waldur-openapi-schema-8.0.1.yaml)
- [API changes](https://api-docs.waldur.com/latest/integrator-guide/APIs/api-changes/waldur-openapi-schema-8.0.1-diff/)

---

## 7.9.8 - 2026-01-21

### Release Summary

- **Release Impact:** Minor release with configuration and documentation updates

### Core Component Activity

- **Waldur Mastermind**: No changes
- **Waldur Homeport**: No changes
- **Waldur Helm**: No changes
- **Waldur Docker Compose**: No changes
- **Waldur Prometheus Exporter**: No changes

### Resources

<!-- - [OpenAPI Schema](../API/waldur-openapi-schema-7.9.8.yaml) -->

## 7.9.7 - 2026-01-17

### Release Summary

- **Release Impact:** Minor release with configuration and documentation updates
- **SDK Updates:** 3 auto-generated clients updated

### Core Component Activity

- **Waldur Mastermind**: No changes
- **Waldur Homeport**: No changes
- **Waldur Helm**: No changes
- **Waldur Docker Compose**: No changes
- **Waldur Prometheus Exporter**: No changes

### SDK Updates (Auto-generated)

- **Python Client**: [12 commits](https://github.com/waldur/py-client/compare/7.9.6...7.9.7)
- **JavaScript Client**: [23 commits](https://github.com/waldur/js-client/compare/7.9.6...7.9.7)
- **Go Client**: [11 commits](https://github.com/waldur/go-client/compare/7.9.6...7.9.7)

### Py Client Highlights

- Release: bump version to 7.9.7.
- Update Waldur Python SDK.
- Update Waldur Python SDK.

### Js Client Highlights

- Release: bump version to 7.9.7.
- 7.9.7-dev.10.
- Update Waldur TypeScript SDK.

### Go Client Highlights

- Update Waldur Go SDK.
- Update Waldur Go SDK.
- Update Waldur Go SDK.

<!-- ### Resources

- [OpenAPI Schema](../API/waldur-openapi-schema-7.9.7.yaml)
-->

## 7.9.6 - 2026-01-07

### Release Summary

- **Release Impact:** Minor release with configuration and documentation updates
- **SDK Updates:** 3 auto-generated clients updated

### Core Component Activity

- **Waldur Mastermind**: No changes
- **Waldur Homeport**: No changes
- **Waldur Helm**: No changes
- **Waldur Docker Compose**: No changes
- **Waldur Prometheus Exporter**: No changes

### SDK Updates (Auto-generated)

- **Python Client**: [25 commits](https://github.com/waldur/py-client/compare/7.9.5...7.9.6)
- **JavaScript Client**: [51 commits](https://github.com/waldur/js-client/compare/7.9.5...7.9.6)
- **Go Client**: [24 commits](https://github.com/waldur/go-client/compare/7.9.5...7.9.6)

### Py Client Highlights

- Release: bump version to 7.9.6.
- Update Waldur Python SDK.
- Update Waldur Python SDK.

### Js Client Highlights

- Release: bump version to 7.9.6.
- 7.9.6-dev.24.
- Update Waldur TypeScript SDK.

### Go Client Highlights

- Update Waldur Go SDK.
- Update Waldur Go SDK.
- Update Waldur Go SDK.

### Resources

- [OpenAPI Schema](https://raw.githubusercontent.com/waldur/api-docs/main/docs/API/waldur-openapi-schema-7.9.6.yaml)
- [API changes](https://api-docs.waldur.com/latest/integrator-guide/APIs/api-changes/waldur-openapi-schema-7.9.6-diff/)

## 7.9.5 - 2025-12-17

### Release Summary

- **Release Impact:** Minor release with configuration and documentation updates

### Core Component Activity

- **Waldur Mastermind**: No changes
- **Waldur Homeport**: No changes
- **Waldur Helm**: No changes
- **Waldur Docker Compose**: No changes
- **Waldur Prometheus Exporter**: No changes

### Resources

- [OpenAPI Schema](https://raw.githubusercontent.com/waldur/api-docs/main/docs/API/waldur-openapi-schema-7.9.5.yaml)
- [API changes](https://api-docs.waldur.com/latest/integrator-guide/APIs/api-changes/waldur-openapi-schema-7.9.5-diff/)

## 7.9.4 - 2025-12-16

### Release Summary

- **Release Impact:** Minor release with configuration and documentation updates
- **SDK Updates:** 3 auto-generated clients updated

### Core Component Activity

- **Waldur Mastermind**: No changes
- **Waldur Homeport**: No changes
- **Waldur Helm**: No changes
- **Waldur Docker Compose**: No changes
- **Waldur Prometheus Exporter**: No changes

### SDK Updates (Auto-generated)

- **Python Client**: [4 commits](https://github.com/waldur/py-client/compare/7.9.3...7.9.4)
- **JavaScript Client**: [7 commits](https://github.com/waldur/js-client/compare/7.9.3...7.9.4)
- **Go Client**: [3 commits](https://github.com/waldur/go-client/compare/7.9.3...7.9.4)

### Js Client Highlights

- Release: bump version to 7.9.4.
- 7.9.4-dev.2.
- Update Waldur TypeScript SDK.

### Resources

- [OpenAPI Schema](https://raw.githubusercontent.com/waldur/api-docs/main/docs/API/waldur-openapi-schema-7.9.4.yaml)
- [API changes](https://api-docs.waldur.com/latest/integrator-guide/APIs/api-changes/waldur-openapi-schema-7.9.4-diff/)

## 7.9.3 - 2025-12-14

### Release Summary

- **Release Impact:** Minor release with configuration and documentation updates

### Core Component Activity

- **Waldur Mastermind**: No changes
- **Waldur Homeport**: No changes
- **Waldur Helm**: No changes
- **Waldur Docker Compose**: No changes
- **Waldur Prometheus Exporter**: No changes

### Resources

- [OpenAPI Schema](https://raw.githubusercontent.com/waldur/api-docs/main/docs/API/waldur-openapi-schema-7.9.3.yaml)
- [API changes](https://api-docs.waldur.com/latest/integrator-guide/APIs/api-changes/waldur-openapi-schema-7.9.3-diff/)

## 7.9.2 - 2025-12-07

### Release Summary

- **Release Impact:** Minor release with configuration and documentation updates
- **SDK Updates:** 3 auto-generated clients updated

### Core Component Activity

- **Waldur Mastermind**: No changes
- **Waldur Homeport**: No changes
- **Waldur Helm**: No changes
- **Waldur Docker Compose**: No changes
- **Waldur Prometheus Exporter**: No changes

### SDK Updates (Auto-generated)

- **Python Client**: [12 commits](https://github.com/waldur/py-client/compare/7.9.1...7.9.2)
- **JavaScript Client**: [19 commits](https://github.com/waldur/js-client/compare/7.9.1...7.9.2)
- **Go Client**: [9 commits](https://github.com/waldur/go-client/compare/7.9.1...7.9.2)

### Py Client Highlights

- Release: bump version to 7.9.2.
- Update Waldur Python SDK.
- Update Waldur Python SDK.

### Js Client Highlights

- Release: bump version to 7.9.2.
- 7.9.2-dev.8.
- Update Waldur TypeScript SDK.

### Go Client Highlights

- Update Waldur Go SDK.
- Update Waldur Go SDK.
- Update Waldur Go SDK.

### Resources

- [OpenAPI Schema](https://raw.githubusercontent.com/waldur/api-docs/main/docs/API/waldur-openapi-schema-7.9.2.yaml)
- [API changes](https://api-docs.waldur.com/latest/integrator-guide/APIs/api-changes/waldur-openapi-schema-7.9.2-diff/)

## 7.9.1 - 2025-11-30

### Release Summary

- **Release Impact:** 23 commits across 4 core repositories
- **Functional Changes:** 82 files changed with +4925/-1030 lines
- **SDK Updates:** 3 auto-generated clients updated from OpenAPI schema

!!! note "Statistics Note"
    Excludes tests, auto-generated files, and SDK client code for accurate development metrics.

### Core Component Activity

- **Waldur Mastermind**: [11 commits](https://github.com/waldur/waldur-mastermind/compare/7.9.0...7.9.1) · 21 files changed (+2791/-557 lines)
- **Waldur Homeport**: [9 commits](https://github.com/waldur/waldur-homeport/compare/7.9.0...7.9.1) · 54 files changed (+2125/-465 lines)
- **Waldur Helm**: [2 commits](https://github.com/waldur/waldur-helm/compare/7.9.0...7.9.1) · 7 files changed (+9/-8 lines)
- **Waldur Docker Compose**: [1 commits](https://github.com/waldur/waldur-docker-compose/compare/7.9.0...7.9.1)
- **Waldur Prometheus Exporter**: No changes

### SDK Updates (Auto-generated)

- **Python Client**: [3 commits](https://github.com/waldur/py-client/compare/7.9.0...7.9.1)
- **JavaScript Client**: [7 commits](https://github.com/waldur/js-client/compare/7.9.0...7.9.1)
- **Go Client**: [3 commits](https://github.com/waldur/go-client/compare/7.9.0...7.9.1)

### Notable Changes

- **Check if WALDUR_OPENPORTAL during routes permission check.** ([349cad4](https://github.com/waldur/waldur-homeport/commit/349cad4) - Waldur Homeport)
- **Allow set of custom cluster issuer name for cert manager.** ([7ee2d14](https://github.com/waldur/waldur-helm/commit/7ee2d14) - Waldur Helm)
- **Workarkound for changed API.** ([23c6904](https://github.com/waldur/waldur-mastermind/commit/23c6904) - Waldur Mastermind)
- **Extend export/import of data.** ([9f50656](https://github.com/waldur/waldur-mastermind/commit/9f50656) - Waldur Mastermind)
- **Set target version to 7.9.1.** ([7fc5104](https://github.com/waldur/waldur-helm/commit/7fc5104) - Waldur Helm)
- **Set target version to 7.9.1.** ([c7dc4e7](https://github.com/waldur/waldur-docker-compose/commit/c7dc4e7) - Waldur Docker Compose)

### Waldur Mastermind Highlights

- Workarkound for changed API.
- Extend export/import of data.
- Add filter to exclude transitional resources with early pending orders.

### Waldur Homeport Highlights

- Fix bad error message when applying for a an available organization with already open request.
- Migrate invitation form to react final form.
- Reallocation limits UI changes.

### Js Client Highlights

- Release: bump version to 7.9.1.
- 7.9.1-dev.2.
- Update Waldur TypeScript SDK.

### Resources

- [OpenAPI Schema](https://raw.githubusercontent.com/waldur/api-docs/main/docs/API/waldur-openapi-schema-7.9.1.yaml)
- [API changes](https://api-docs.waldur.com/latest/integrator-guide/APIs/api-changes/waldur-openapi-schema-7.9.1-diff/)

---

## 7.9.0 - 2025-11-30

### Release Summary

- **Release Impact:** 16 commits across 4 core repositories
- **Functional Changes:** 114 files changed with +1405/-927 lines
- **SDK Updates:** 3 auto-generated clients updated from OpenAPI schema

!!! note "Statistics Note"
    Excludes tests, auto-generated files, and SDK client code for accurate development metrics.

### Core Component Activity

- **Waldur Mastermind**: [8 commits](https://github.com/waldur/waldur-mastermind/compare/7.8.9...7.9.0) · 11 files changed (+377/-7 lines)
- **Waldur Homeport**: [3 commits](https://github.com/waldur/waldur-homeport/compare/7.8.9...7.9.0) · 99 files changed (+1023/-915 lines)
- **Waldur Helm**: [4 commits](https://github.com/waldur/waldur-helm/compare/7.8.9...7.9.0) · 4 files changed (+5/-5 lines)
- **Waldur Docker Compose**: [1 commits](https://github.com/waldur/waldur-docker-compose/compare/7.8.9...7.9.0)
- **Waldur Prometheus Exporter**: No changes

### SDK Updates (Auto-generated)

- **Python Client**: [3 commits](https://github.com/waldur/py-client/compare/7.8.9...7.9.0)
- **JavaScript Client**: [5 commits](https://github.com/waldur/js-client/compare/7.8.9...7.9.0)
- **Go Client**: [2 commits](https://github.com/waldur/go-client/compare/7.8.9...7.9.0)

### Notable Changes

- **[WAl-9443] Show review summary on in review proposals.** ([46b54e2](https://github.com/waldur/waldur-homeport/commit/46b54e2) - Waldur Homeport)
- **Set target version to 7.9.0.** ([9d3756c](https://github.com/waldur/waldur-helm/commit/9d3756c) - Waldur Helm)
- **Revert "Revert "Remove leftover path modifications"".** ([5ee8f11](https://github.com/waldur/waldur-helm/commit/5ee8f11) - Waldur Helm)
- **Fix ingress condition.** ([63903a7](https://github.com/waldur/waldur-helm/commit/63903a7) - Waldur Helm)
- **Revert "Remove leftover path modifications".** ([d8dd890](https://github.com/waldur/waldur-helm/commit/d8dd890) - Waldur Helm)
- **Set target version to 7.9.0.** ([58ceaa9](https://github.com/waldur/waldur-docker-compose/commit/58ceaa9) - Waldur Docker Compose)

### Waldur Mastermind Highlights

- Cleanup unused migration.
- Add readonly viewset to list checklists for call organizers.
- Expose additional fields for invoice items.

### Resources

- [OpenAPI Schema](https://raw.githubusercontent.com/waldur/api-docs/main/docs/API/waldur-openapi-schema-7.9.0.yaml)
- [API changes](https://api-docs.waldur.com/latest/integrator-guide/APIs/api-changes/waldur-openapi-schema-7.9.0-diff/)

---

## 7.8.9 - 2025-11-30

### Release Summary

- **Release Impact:** 4 commits across 3 core repositories
- **Functional Changes:** 8 files changed with +243/-38 lines
- **SDK Updates:** 2 auto-generated clients updated from OpenAPI schema

!!! note "Statistics Note"
    Excludes tests, auto-generated files, and SDK client code for accurate development metrics.

### Core Component Activity

- **Waldur Mastermind**: [2 commits](https://github.com/waldur/waldur-mastermind/compare/7.8.8...7.8.9) · 6 files changed (+240/-35 lines)
- **Waldur Homeport**: No changes
- **Waldur Helm**: [1 commits](https://github.com/waldur/waldur-helm/compare/7.8.8...7.8.9) · 2 files changed (+3/-3 lines)
- **Waldur Docker Compose**: [1 commits](https://github.com/waldur/waldur-docker-compose/compare/7.8.8...7.8.9)
- **Waldur Prometheus Exporter**: No changes

### SDK Updates (Auto-generated)

- **Python Client**: [1 commits](https://github.com/waldur/py-client/compare/7.8.8...7.8.9)
- **JavaScript Client**: [1 commits](https://github.com/waldur/js-client/compare/7.8.8...7.8.9)

### Notable Changes

- **Request deletion of offeringuser upon removal from project.** ([9135636](https://github.com/waldur/waldur-mastermind/commit/9135636) - Waldur Mastermind)
- **Add validation that resources belong to the same offering for limit reallocation.** ([3c8adcd](https://github.com/waldur/waldur-mastermind/commit/3c8adcd) - Waldur Mastermind)
- **Set target version to 7.8.9.** ([39c5fea](https://github.com/waldur/waldur-helm/commit/39c5fea) - Waldur Helm)
- **Set target version to 7.8.9.** ([fad7a57](https://github.com/waldur/waldur-docker-compose/commit/fad7a57) - Waldur Docker Compose)

### Resources

---
