# Decision records

Short notes recording decisions that extend or contradict the three design documents
(`functional_design.md`, `architecture.md`, `technical_design.md`).

The design documents describe the agreed design and should stay readable as a coherent whole.
When implementation forces a choice that those documents didn't anticipate — or that goes
against what they say — the reasoning goes here rather than being folded silently into them.

Write one when a decision would surprise someone who had read only the design documents, or
when it closes off an option those documents deliberately left open. Routine implementation
choices don't need one.

```bash
cp docs/decisions/template.md docs/decisions/0002-short-slug.md
```

Records are numbered sequentially and never renumbered. A record is never edited to reverse
its decision; instead a new record supersedes it and says so.

| # | Decision | Status |
| --- | --- | --- |
| [0001](0001-local-enforcement-of-main-protection.md) | Enforce main protection locally rather than on GitHub | Superseded by 0009 |
| [0002](0002-manage-the-host-with-ansible.md) | Manage the host with Ansible, with secrets in ansible-vault | Accepted |
| [0003](0003-visual-direction-atelier-sage.md) | Visual direction: Atelier Sage | Accepted |
| [0004](0004-deliver-mail-directly-rather-than-through-a-smarthost.md) | Deliver mail directly rather than through a smarthost | Accepted |
| [0005](0005-ship-releases-from-the-operators-machine.md) | Ship releases from the operator's machine rather than pulling on the host | Superseded by 0007 |
| [0006](0006-certbot-keeps-a-certificate-where-nginx-reads-it.md) | certbot keeps a certificate where nginx reads it, and nginx watches the file | Superseded by 0008 |
| [0007](0007-the-host-pulls-releases-from-the-public-repository.md) | The host pulls releases from the public repository | Accepted |
| [0008](0008-tls-ends-at-a-reverse-proxy-in-front-of-the-server.md) | TLS ends at a reverse proxy in front of the server | Accepted |
| [0009](0009-github-protects-main.md) | GitHub protects main | Accepted |
| [0010](0010-ssh-accepts-the-operators-password.md) | SSH accepts the operator's password, and the operator is an existing account | Superseded by 0011 |
| [0011](0011-the-first-run-asks-for-passwords-and-stores-none.md) | The first run asks for passwords and stores none | Accepted |
| [0012](0012-ansible-is-run-directly.md) | Ansible is run directly, not through a wrapper script | Accepted |
| [0013](0013-the-server-is-at-home.md) | The server is a machine at home, not a rented VPS | Accepted |
| [0014](0014-the-application-cannot-see-visitors-addresses.md) | The application cannot see visitors' addresses | Accepted |
| [0015](0015-links-in-text-and-a-shared-tag-list.md) | Links in admin text, and timeline tags from a shared list | Accepted |
| [0016](0016-the-timeline-stands-apart-from-the-portfolio.md) | The timeline stands apart from the portfolio | Accepted |
| [0017](0017-clients-can-choose-photographs.md) | A client gallery can ask the client to choose photographs | Accepted |
