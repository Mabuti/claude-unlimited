# Claude Unlimited is deprecated — it continues as Tokenwell

**Claude Unlimited is deprecated and is no longer supported or maintained.** It will receive no
further fixes, features or security updates.

Development continues as **Tokenwell**, in a new repository:

**https://github.com/Mabuti/tokenwell**

**[Migrate to Tokenwell](https://github.com/Mabuti/tokenwell/blob/main/docs/migrating-from-claude-unlimited.md)**
— the step-by-step migration guide.

This repository is archived. Its history and releases are kept here as a record only. Please open
issues and pull requests against Tokenwell, not here.

## Upgrading an existing install

Install once from the new location:

```bash
curl -fsSL https://raw.githubusercontent.com/Mabuti/tokenwell/main/install.sh | bash
```

On Windows, use the PowerShell one-liner in the Tokenwell README.

The installer backs up `~/.claude-unlimited` first, then moves your data to `~/.tokenwell`, keeps your
accounts and usage history, and replaces the old login service with the new one. The `cu` and
`claude-unlimited` commands keep working alongside the new `tokenwell` and `tw` commands. See the
[migration guide](https://github.com/Mabuti/tokenwell/blob/main/docs/migrating-from-claude-unlimited.md)
and "Upgrading from Claude Unlimited" in the Tokenwell README for the details.

The built-in updater of Claude Unlimited looks for releases in this repository only, so it will never
install Tokenwell. Reinstall once with the command above.

## License

MIT. Tokenwell is derived from
[DevDock-AI/claude-unlimited](https://github.com/DevDock-AI/claude-unlimited).
