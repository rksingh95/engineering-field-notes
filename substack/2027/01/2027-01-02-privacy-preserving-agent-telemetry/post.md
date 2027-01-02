---
title: You turned off prompt logging. Your AI agent can still leak.
subtitle: Titles, error messages and step names carry more than you think.
tags: AI Security, AI Agents, AI Engineering
code: examples/observability/clean-telemetry
---

You did the right thing. Prompt logging is off. What your customers write never reaches your monitoring tool.

Then you look at the name of a chat in the dashboard: "Anna Berg wants to cancel her booking".

Nobody logged the prompt. The title did it for you.

## It happens to the big ones too

Anthropic has just told its users about something like this. Chat, project and artifact titles went to a company that checks for fraud. Full conversations didn't, they say. But a title is usually a short summary of the chat, and sometimes it's the prompt word for word.

The fraud company didn't need the titles. Nobody meant to send them.

Titles don't feel like content. They feel like a label, so nobody asks the question.

## Where the words hide

If you run an agent, these are the places I'd look at first:

- **Titles and names.** A step called "search for Anna Berg" is a customer record.
- **Error messages.** "No match for anna.berg@example.com" ends up in your error tool.
- **Tool inputs and results.** Somebody switches them on to chase a bug and forgets to switch them off.
- **Web addresses.** Search words love to sit in there.

## Make a list of what may leave

Most filters work the other way round. They look for bad things, like email addresses, and remove them. You'll always miss one.

So turn it around. Write down what may leave, and throw away the rest.

![An agent records everything. A filter on your side lets only time, tokens and the result through to the monitoring tool, and throws away anything that looks wrong.](diagram.png)

```python
OPERATIONS = {"search_docs", "answer_question"}
RESULTS = {"ok", "not_found", "error"}


def one_of(names):
    return lambda value: isinstance(value, str) and value in names


def whole_number(value):
    return type(value) is int and value >= 0


ALLOWED = {
    "operation": one_of(OPERATIONS),
    "result": one_of(RESULTS),
    "duration_ms": whole_number,
    "tokens": whole_number,
}


def clean(event):
    """Return only what may leave, or None if the event can't be trusted."""
    for field, is_fine in ALLOWED.items():
        if field not in event or not is_fine(event[field]):
            return None
    return {field: event[field] for field in ALLOWED}
```

Two checks: is the field on the list, and does the value look right? The second one matters. If "operation" is on your list and somebody puts a name into it, a list of fields won't save you.

Give it an error with a title and an email address in it, and this comes out:

```
{'operation': 'search_docs', 'result': 'error', 'duration_ms': 840, 'tokens': 312}
```

You still see what failed, how long it took and what it cost. You don't see Anna.

If you use OpenTelemetry, its collector has a redaction processor that works with a list of allowed keys. Read what it covers, though. It's about attributes, so check the names of your steps and your events yourself.

## Try to catch yourself

Here's a test you can do today:

1. Make up a word that can't appear by accident, like `MARKER-7391`.
2. Put it everywhere: in a chat, a title, a tool input, an error.
3. Look at what really arrives at the other company. Not at your settings. At the data.

If you find the word, you've found your leak. And it was only a made-up word.

## What it costs you

Debugging gets harder. You'll sit there at some point and wish you could read the message. I'd still do it this way, and keep a separate place for the full details, with few people who can open it and a date when it gets deleted.

Check what leaves, not only what you log.

**Which tool knows more about your customers than it needs to?**

The code is [on GitHub](https://github.com/rksingh95/field-notes-code/tree/main/examples/observability/clean-telemetry). Take it, change it, and open an issue if you find a mistake.

More to read: [Anthropic: what was shared](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider), [OpenTelemetry: handling sensitive data](https://opentelemetry.io/docs/security/handling-sensitive-data/), [OpenTelemetry: redaction processor](https://github.com/open-telemetry/opentelemetry-collector-contrib/blob/main/processor/redactionprocessor/README.md).
