# Microsoft Teams Account Surrender and License Reduction

## Purpose

Use this procedure when an employee has left the organisation or an account has been approved as inactive. It records the access shutdown, preservation of business data, removal of paid service licenses, and (where applicable) reduction of the organisation’s purchased license quantity.

## Important: sequence matters

**Back up and verify required data before removing licenses.** Removing a license can stop access to services and may affect the mailbox or OneDrive data. Keeping the user account does not guarantee that the user can continue using Teams or viewing messages after its Teams license is removed.

This procedure keeps the account in the directory unless HR/IT separately approves deletion. It blocks the account from being used while preserving approved data. Do not share a reset password with the former user.

## Scope and roles

- **HR / manager:** confirms the departure or inactivity, required retention, and destination for the records.
- **Microsoft 365 administrator:** blocks access, performs or coordinates backup, removes licenses, and records the results.
- **Information owner / records or compliance team:** confirms whether mail, Teams messages, and other records must be retained or placed on hold.

## Procedure

### 1. Open and approve the surrender record

Before making changes, record the account and obtain the required HR/manager approval. Confirm whether the account is a member account in your tenant or an external/guest account. For a guest, your organisation can manage access to its own resources; the guest’s home organisation controls the guest’s account and home-tenant data.

Record the details in the **Surrender Record** at the end of this document.

### 2. Secure the account

1. In the Microsoft Entra admin center, **block sign-in** for the account. Do not delete the account as part of this procedure.
2. Revoke active sign-in sessions / refresh tokens.
3. Reset the password to a unique, secure value in accordance with the organisation’s credential policy. Store any required administrator credential only in the approved password vault; do not include it in this record or send it to the former user.
4. Record the time and administrator who completed the actions.

Blocking sign-in and revoking sessions are the controls that prevent further access. A password reset alone should not be treated as a substitute.

### 3. Confirm what must be preserved

Agree the preservation scope with HR and the information owner before removing any service plans. At minimum, consider:

- The user’s OneDrive files and folders.
- Files in Teams standard, private, and shared channels (these are stored in SharePoint sites).
- Teams chat attachments (often stored in OneDrive).
- Teams chat and channel messages, if required by policy, legal hold, or business need. These require an appropriate Microsoft Purview retention/eDiscovery process or a Teams-aware backup; copying OneDrive files does **not** back up message history.
- Exchange mailbox data and other licensed workloads, if applicable.

Record excluded data and the reason for exclusion. If retention, a legal hold, or an investigation applies, obtain the records/compliance team’s instructions before changing licenses or data.

### 4. Back up OneDrive and other approved data

1. In the Microsoft 365 admin center, open the user’s account and use the available OneDrive access option, or locate the user’s OneDrive from the SharePoint admin center. Admin center labels may vary.
2. Copy the approved OneDrive content to the organisation’s restricted **HR folder** used for former/inactive users. Confirm the destination is organisation-controlled, access is limited to authorised HR/IT staff, and the folder is covered by the organisation’s retention and backup policies.
3. Preserve other approved data using the appropriate workload process. For Teams channel files, include the relevant SharePoint site(s). For Teams messages or mailbox data, use the approved Purview or backup/export process.
4. Do not assume a simple file copy preserves version history, metadata, sharing permissions, or external sharing links. If any of those are required, use an approved backup/migration method that preserves them and record the method.
5. Verify the backup before proceeding: check expected folders/files and approximate item counts or size, open a representative sample, confirm access permissions, and confirm any required message/mailbox export completed. Resolve discrepancies before removing licenses.

Record the source, destination, backup date, method, verification results, and any exceptions in the Surrender Record.

### 5. Unassign paid licenses and confirm services are stopped

Only after required backups and preservation actions are verified:

1. In the Microsoft 365 admin center (`admin.microsoft.com`), go to **Users > Active users**, select the user, and open **Licenses and apps** (the labels may vary).
2. Unassign the applicable Microsoft 365 license(s) and/or service plans, including Teams and any other paid services that should stop. Save the changes.
3. Re-open the user’s license details and confirm that the intended paid service plans are no longer assigned. Record the license SKU(s) removed and the verification date.
4. Confirm the user can no longer access the paid services that were meant to stop. Do not test by sharing a password with the former user; use approved administrator checks.

**Access consequence:** once the Teams service license is removed, the user should not be expected to sign in to Teams to browse messages. If continued user access to messages is required, do not remove the required Teams/mailbox license until an approved alternative has been arranged. A backup or compliance export preserves records but is not the same as user access in Teams.

### 6. Reduce the purchased license quantity

Unassigning a license from a user frees it for reassignment, but it may **not** reduce the number of licenses the organisation is billed for.

1. In the Microsoft 365 admin center, open **Billing > Your products** (or the relevant subscription page) and identify the subscription and available quantity controls.
2. If the subscription permits a quantity reduction, reduce the purchased quantity by the approved number of seats and record the effective date and any billing-term conditions.
3. If licenses are supplied through a Cloud Solution Provider (CSP), reseller, or other agreement, request the seat reduction from that provider and record their confirmation and effective date.
4. Verify and record the updated purchased/assigned quantities. Do not report a cost reduction as complete until the subscription/provider confirms the billable quantity has changed.

### 7. Close out and retain the account

1. Confirm the account remains in the directory and is blocked from sign-in, unless a separate approved instruction says otherwise.
2. Keep the account and preserved data for the applicable retention period. Do not delete the account or its source data until the retention/hold requirements and HR approval have been checked.
3. Store this completed record in the approved restricted HR/IT location.

## Surrender Record

| Field | Record |
|---|---|
| User name |  |
| User principal name (UPN) |  |
| Account type (member / guest / other) |  |
| Department / manager |  |
| Reason (left organisation / inactive / other) |  |
| Last working day or inactivity approval date |  |
| HR case / approval reference |  |
| HR or manager approver |  |
| Records/compliance contact and retention/hold decision |  |
| Administrator completing process |  |
| Date and time (include time zone) |  |

### Access security

| Check | Completed / date / notes |
|---|---|
| Sign-in blocked |  |
| Sessions revoked |  |
| Password reset completed; credential stored only in approved vault (if applicable) |  |
| Account retained and not deleted |  |

### Data preservation and backup

| Data/workload | Required? | Method and source | Destination / export reference | Verification result / exception |
|---|---|---|---|---|
| OneDrive files and folders |  |  |  |  |
| Teams channel files / SharePoint sites |  |  |  |  |
| Teams chat/channel messages |  |  |  |  |
| Teams chat attachments |  |  |  |  |
| Exchange mailbox |  |  |  |  |
| Other (specify) |  |  |  |  |

**Backup verification notes:**  


### License and closure

| Field | Record |
|---|---|
| License SKU(s) unassigned |  |
| Service plans confirmed stopped |  |
| License unassignment completed by / date |  |
| Purchased subscription quantity before change |  |
| Purchased subscription quantity after change |  |
| Provider / billing confirmation and effective date (if applicable) |  |
| Exceptions, outstanding actions, or follow-up owner |  |
| Final HR/IT sign-off and date |  |
