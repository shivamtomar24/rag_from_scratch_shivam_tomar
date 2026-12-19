doc_id: IT-104
category: security
effective_date: 2026-03-01
title: Security Incident Reporting SOP

# Security Incident Reporting SOP

## Purpose and severity

Northstar Works uses a fictional four-level incident classification. SEV1 is a confirmed major service compromise or widespread sensitive-data exposure. SEV2 is a credible security event with limited impact or material uncertainty. SEV3 is a localized issue without confirmed sensitive impact. SEV4 is a benign observation. The initial severity may change as evidence develops.

## Initial notification

All suspected security incidents should be sent to the security incident channel as soon as identified. Missing company laptops have a specific one-hour reporting requirement under IT-103. A suspected credential leak should be reported within 30 minutes of discovery. These clocks begin at discovery, not when a ticket is assigned. A user should not wait for certainty before raising a credible concern.

## Escalation clock

For SEV1, the on-call security lead acknowledges within 15 minutes and assembles an incident bridge within 30 minutes. For SEV2, acknowledgment target is 30 minutes and an owner is named within one hour. These are internal response targets, not contractual breach-notification deadlines. Legal and privacy teams decide any external reporting requirements case by case.

## Evidence handling

Record the time, affected system, observable symptoms, and actions already taken. Do not paste secrets, customer personal data, or access tokens into a general ticket. Preserve relevant logs and isolate affected systems when directed. Device wipes require the approvals in IT-103; immediate deletion can destroy evidence. Employees should not investigate a suspected attacker themselves.

## Communication and handoff

Only the incident commander or an authorized delegate sends organization-wide incident updates. The first internal status note includes known facts, uncertainties, owner, and next update time. SEV1 updates are scheduled at least every 60 minutes during active containment; SEV2 updates at least every four hours. Do not claim a breach is resolved simply because alerts stop.

## Closure and follow-up

The incident commander documents containment, recovery validation, residual risk, and closure approval. A SEV1 review is initiated within three business days, while SEV2 review is initiated within seven. Action items have named owners and due dates. Patch deadlines in IT-102 and account disablement in IT-101 still apply unless a recorded incident exception changes the sequence.

## Worked scenarios and interpretation notes

Example A: A team member asks whether an urgent deadline changes the rule in this document. The answer is no unless the relevant control owner approves and records a specific exception. Staff should cite the policy identifier IT-104, preserve the request ticket, and distinguish a request for permission from permission already granted. An operational shortcut should never be treated as an implicit waiver.

Example B: Two procedures appear to overlap. First identify the type of event, then use the most specific requirement for that event. Keep the timestamps and evidence separate from assumptions. A general workflow does not override a narrower security deadline, and a logistical return window does not extend digital access. When uncertain, escalate to the named owner rather than inventing a new deadline.

Example C: An auditor asks for proof that the policy was followed. Provide the dated request, owner decision, relevant asset or account identifier, and closure record. Do not provide passwords or personal customer data as evidence. These examples belong to a fictional training corpus and should never be represented as a real employer requirement.
