---
name: cloudflare-email-service
description: Implements and troubleshoots Cloudflare Email Sending, inbound Email Routing, Email Workers and transactional delivery. Not for marketing campaigns.
---

# Cloudflare email

Check the target account, domain and environment against [Email Service](https://developers.cloudflare.com/email-service/) and project-local `wrangler email --help`. Sending and routing are separate. Confirm onboarding, DNS and verified destinations before changing domain settings or sending real mail.

- **Outbound Worker:** prefer a `send_email` binding over API keys. Check generated types for `from.email`, `replyTo`, recipients, headers and attachment limits. For [Agents SDK](https://developers.cloudflare.com/agents/examples/email-agent/) check `onEmail` and `replyToEmail`.
- **External app:** use the [REST schema](https://developers.cloudflare.com/api/resources/email_sending) (`from.address`, `reply_to`) and a scoped bearer token in a secret store. Never expose credentials to the client or logs.
- **Inbound:** trace the routing rule to a verified forwarding address or Worker `email()` handler. `message.raw` is single-use; buffer once within size limits if multiple consumers need it. Use `postal-mime` when parsing MIME.

Use an onboarded From domain and include text with HTML. Test the handler with fixtures and inspect failure handling. For an approved live test, send only to a controlled real mailbox. Distinguish API acceptance from inbox delivery; inspect SPF, DKIM, DMARC alignment, bounces and suppressions before retrying.
