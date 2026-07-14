# Identity

This directory defines AI-native identities, credential references, and bootstrap flows.

It stores:

- manifests
- key references
- role policies
- bootstrap scripts

It must not store raw long-lived production secrets.

Actual resolved credentials belong under `.platform/local/`, which is ignored by Git.
