# devtools-cli

A compact command-line toolbox for common developer workflows.

## Commands
- `devtools analyze [PATH]`: count files, total bytes, and file extensions.
- `devtools analyze [PATH] --json`: print the report as JSON.
- `devtools git-status [PATH]`: show concise Git status.

## Install
```bash
git clone https://github.com/Marconieb/devtools-cli.git
cd devtools-cli
python -m pip install -e .
```

## Examples
```bash
devtools analyze .
devtools analyze ~/projects/my-app --json
devtools git-status .
```

## Development
```bash
python -m pip install -e ".[test]"
python -m pytest
```

The toolkit uses the standard library and does not modify repositories or run destructive commands.

## Roadmap
Dependency inspection, safe cleanup previews, branch summaries, and an extensible command interface.

## License
MIT. See [LICENSE](LICENSE).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development and bug-report guidance.
