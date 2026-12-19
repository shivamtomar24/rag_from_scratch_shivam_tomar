doc_id: IT-105
category: data
effective_date: 2026-03-10
title: Data Classification and Retention

# Data Classification and Retention

## Categories

Northstar Works classifies fictional business information as Public, Internal, Confidential, or Restricted. Public material is approved for external distribution. Internal material is intended for staff and approved service providers. Confidential includes commercial plans and nonpublic contracts. Restricted includes credentials, sensitive customer exports, and recovery secrets. Classification is based on content, not file extension.

## Storage rules

Restricted files must remain in approved managed storage with role-based access and audit logging. They may not be copied to personal drives or sent through consumer messaging apps. Confidential documents can be shared with external partners only through approved managed links with expiration dates. Internal information may be shared within the company but is not automatically public.

## Retention examples

Routine IT support tickets are retained for 365 days after closure unless an active hold applies. Endpoint compliance snapshots are retained for 180 days as described in IT-102. Access review decisions are retained for 24 months. Security incident records are retained for 36 months after closure, subject to legal hold. These are synthetic training values and not legal retention advice.

## Deletion and holds

A deletion request does not override an active legal hold. The data owner and legal contact must confirm hold status before a purge. A file that is copied into an incident record inherits the incident record retention rule for that copy. Staff should avoid duplicating Restricted data into support tickets, since duplication increases exposure and retention complexity.

## Export approvals

Customer dataset exports require the data owner and privacy reviewer to approve the destination and purpose. A manager alone cannot approve an unrestricted export. Temporary access to the export system is governed by IT-101, while the classification of exported content remains Restricted. An approved export does not authorize onward redistribution.

## Cross-policy examples

A stolen encrypted laptop is reported under IT-103 and triaged under IT-104 even if no exposure is confirmed. Encryption under IT-102 reduces risk but does not change the initial reporting deadline. An offboarded contractor cannot retain VPN access to retrieve an old report; a sponsor must arrange a compliant transfer before the end date.

## Worked scenarios and interpretation notes

Example A: A team member asks whether an urgent deadline changes the rule in this document. The answer is no unless the relevant control owner approves and records a specific exception. Staff should cite the policy identifier IT-105, preserve the request ticket, and distinguish a request for permission from permission already granted. An operational shortcut should never be treated as an implicit waiver.

Example B: Two procedures appear to overlap. First identify the type of event, then use the most specific requirement for that event. Keep the timestamps and evidence separate from assumptions. A general workflow does not override a narrower security deadline, and a logistical return window does not extend digital access. When uncertain, escalate to the named owner rather than inventing a new deadline.

Example C: An auditor asks for proof that the policy was followed. Provide the dated request, owner decision, relevant asset or account identifier, and closure record. Do not provide passwords or personal customer data as evidence. These examples belong to a fictional training corpus and should never be represented as a real employer requirement.
