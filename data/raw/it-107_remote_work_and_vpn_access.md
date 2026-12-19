doc_id: IT-107
category: security
effective_date: 2026-04-15
title: Remote Work and VPN Access

# Remote Work and VPN Access

## Eligibility

Remote access to internal applications uses managed devices with compliant encryption and patch status. Standard staff authenticate through SSO and approved multifactor authentication. Contractors require an active sponsorship record. VPN is not a substitute for authorization to a particular application; application owners still control access.

## Session policy

VPN sessions are limited to 12 hours and must reauthenticate after expiry. Five consecutive failed authentication attempts trigger a temporary 15-minute lockout and a help-desk notification. Users must not share session tokens or route company traffic through unauthorized proxy services. Shared home computers are not eligible for Restricted data access.

## Travel and offline work

Employees traveling internationally must notify the security team before connecting from a newly approved region. An offline laptop can store only previously authorized content within classification rules. A 21-day device check-in gap requires endpoint compliance review under IT-102 before protected access resumes. A traveler may request a documented patch exception but cannot assume one is granted.

## Contract end precedence

For contractors, VPN access stops at 18:00 local time on the recorded engagement end date. This applies even when a 12-hour VPN session would otherwise remain valid, and even when the laptop has not yet been returned. Only a renewal approved before expiration can extend the engagement; neither the VPN session limit nor the equipment return window overrides IT-101.

## Troubleshooting

The help desk may inspect client logs, device compliance state, and SSO error codes. It must never ask for a password, recovery key, or MFA one-time code. If a credential leak is suspected, the incident channel must be notified within 30 minutes under IT-104. Routine VPN slowness without suspicious indicators is a support issue, not automatically a security incident.

## Monitoring and exceptions

VPN audit events include user, device, timestamp, source region, and session outcome. Security reviews anomalous location changes and repeated failed logins. Exception tickets must name a business owner, compensating control, and expiry. Security may revoke access immediately during an investigation, independent of the normal contractor end date.

## Worked scenarios and interpretation notes

Example A: A team member asks whether an urgent deadline changes the rule in this document. The answer is no unless the relevant control owner approves and records a specific exception. Staff should cite the policy identifier IT-107, preserve the request ticket, and distinguish a request for permission from permission already granted. An operational shortcut should never be treated as an implicit waiver.

Example B: Two procedures appear to overlap. First identify the type of event, then use the most specific requirement for that event. Keep the timestamps and evidence separate from assumptions. A general workflow does not override a narrower security deadline, and a logistical return window does not extend digital access. When uncertain, escalate to the named owner rather than inventing a new deadline.

Example C: An auditor asks for proof that the policy was followed. Provide the dated request, owner decision, relevant asset or account identifier, and closure record. Do not provide passwords or personal customer data as evidence. These examples belong to a fictional training corpus and should never be represented as a real employer requirement.
