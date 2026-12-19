doc_id: IT-102
category: endpoint
effective_date: 2026-02-01
title: Device Encryption and Patch Standard

# Device Encryption and Patch Standard

## Coverage

Northstar Works issues managed Windows, macOS, and Linux workstations to employees and approved contractors. The endpoint team maintains asset tags, assigned custodian, encryption status, and operating system version. Personally owned computers cannot be enrolled in the privileged administration profile, even if they have current antivirus software. Shared kiosk devices follow a separate restricted image.

## Baseline encryption

Full-disk encryption is mandatory before any company file is downloaded. Recovery keys must be escrowed in the approved device management tenant and never pasted into chat or support tickets. A laptop that reports encryption suspended for longer than two hours is quarantined from sensitive applications until the endpoint team confirms protection is restored. A user screenshot is not sufficient proof of compliance.

## Patch windows

Critical actively exploited security patches are targeted within 48 hours of vendor release. Other critical patches have a seven-calendar-day target; high-severity patches have 14 calendar days. These are remediation targets, not automatic permission to bypass compatibility tests. A patch exception requires a ticket with the affected asset, exposure, mitigation, owner, and expiry. The security team may shorten a window for a specific threat.

## Restart and travel

Users receive two reminders before an enforced restart where the management platform supports it. Travel does not automatically extend a patch deadline. A traveler who cannot connect should contact the help desk and request a documented exception before the deadline. Devices offline for 21 consecutive days must complete a compliance check before regaining access to protected systems.

## Incident boundaries

Suspected malware, stolen equipment, or exposed recovery material is reported using IT-104, not postponed until the next patch cycle. Device quarantine is a containment step; it is not proof that data was copied. The endpoint team preserves logs and works with security before wiping a device. If the employee is leaving, account disablement follows IT-101 independently of the physical device status.

## Audit trail

The endpoint team exports a weekly compliance snapshot listing asset tag, encryption state, last check-in, and missing patches. The asset owner validates false positives within three business days. Reports are retained for 180 days in the fictional audit repository. This standard does not grant permission to store customer files locally; data handling is governed by IT-105.

## Worked scenarios and interpretation notes

Example A: A team member asks whether an urgent deadline changes the rule in this document. The answer is no unless the relevant control owner approves and records a specific exception. Staff should cite the policy identifier IT-102, preserve the request ticket, and distinguish a request for permission from permission already granted. An operational shortcut should never be treated as an implicit waiver.

Example B: Two procedures appear to overlap. First identify the type of event, then use the most specific requirement for that event. Keep the timestamps and evidence separate from assumptions. A general workflow does not override a narrower security deadline, and a logistical return window does not extend digital access. When uncertain, escalate to the named owner rather than inventing a new deadline.

Example C: An auditor asks for proof that the policy was followed. Provide the dated request, owner decision, relevant asset or account identifier, and closure record. Do not provide passwords or personal customer data as evidence. These examples belong to a fictional training corpus and should never be represented as a real employer requirement.
