# Social drafts — 2 January 2027

*Editorial date; not a social publication record. Attach the [1920×1080 diagram](../../../exports/2027/01/2027-01-02-privacy-preserving-agent-telemetry.png).*

## LinkedIn

You disabled prompt logging. Your AI agent might still leak sensitive information through a conversation title, tool result or exception message.

Observability deserves the same architectural scrutiny as an API.

- Minimize telemetry at the source.
- Validate allowed fields AND their values.
- Export only the sanitized record.

Keep latency, token usage and outcome codes. Leave confidential content inside the trust boundary.

The goal isn't less observability. It's safer observability.

Today's Engineering Field Notes:
https://github.com/rksingh95/engineering-field-notes/blob/main/articles/2027/01/2027-01-02-privacy-preserving-agent-telemetry.md

#AIEngineering #Observability #SoftwareArchitecture

## Threads

Disabling prompt logging isn't enough.

Span names, tool results and exception messages can still expose confidential data.

Validate telemetry before it leaves your trust boundary. Keep the signal, not the secrets.

https://github.com/rksingh95/engineering-field-notes/blob/main/articles/2027/01/2027-01-02-privacy-preserving-agent-telemetry.md
