doc_id: IT-101
category: identity
effective_date: 2026-01-15
title: Identity and Access Lifecycle

# Identity and Access Lifecycle

## Scope and ownership

The fictional Northstar Works identity team owns employee accounts, directory groups, single sign-on, and routine access reviews. People Operations is the authoritative source for employee start and end dates. The sponsoring manager is accountable for the business need, while the identity team executes technical provisioning. Contractors have a separate sponsorship record and must not be treated as employees simply because they use a company laptop.

## Joiner workflow

For a new employee, the manager submits an access request at least three business days before the start date. The identity team creates a disabled account first, verifies the personnel record, and activates access no earlier than 08:00 local time on the confirmed start date. Standard groups are assigned by role profile. Access to finance exports, production infrastructure, or customer datasets is never granted by the default role profile.

## Privileged and temporary access

Privileged access requires both the system owner and security duty officer to approve the ticket before activation. Temporary privileged grants expire after eight hours unless the two approvers explicitly renew them. Emergency restoration may use the documented break-glass account, but its use triggers a security review within one business day. A manager approval alone is insufficient for production administrator rights.

## Leavers and contractors

People Operations signals employee departure, and the identity team disables interactive sign-in by the recorded termination time. For contractors, the sponsor must specify an engagement end date; VPN and SSO access terminate at 18:00 local time on that date, even if equipment return is pending. A renewal must be approved before expiry and cannot be backdated. This rule takes precedence over the standard seven-day equipment return window in IT-103.

## Review evidence

System owners certify privileged memberships every 30 calendar days and ordinary business groups every 90 days. Each review records reviewer, timestamp, group, and decision. Unreviewed access is escalated to security after five business days, not silently extended. The help desk can reset authentication factors only after identity verification; it cannot override a rejected privileged request.

## Exceptions and interpretation

A project launch is not an exception by itself. Any deviation must identify a control owner, compensating measure, and end date. Identity exceptions are recorded in the access register and expire within 14 days unless security approves a shorter interval. Questions about endpoint custody belong to IT-103, while incident notification deadlines belong to IT-104.

## Worked scenarios and interpretation notes

Example A: A team member asks whether an urgent deadline changes the rule in this document. The answer is no unless the relevant control owner approves and records a specific exception. Staff should cite the policy identifier IT-101, preserve the request ticket, and distinguish a request for permission from permission already granted. An operational shortcut should never be treated as an implicit waiver.

Example B: Two procedures appear to overlap. First identify the type of event, then use the most specific requirement for that event. Keep the timestamps and evidence separate from assumptions. A general workflow does not override a narrower security deadline, and a logistical return window does not extend digital access. When uncertain, escalate to the named owner rather than inventing a new deadline.

Example C: An auditor asks for proof that the policy was followed. Provide the dated request, owner decision, relevant asset or account identifier, and closure record. Do not provide passwords or personal customer data as evidence. These examples belong to a fictional training corpus and should never be represented as a real employer requirement.
