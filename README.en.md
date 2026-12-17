# Cerune-Lang

[日本語](README.md) | English

[Projects and commands](docs/projects.en.md) · [Development workflows](docs/workflows.en.md) · [Contributing](translations/CONTRIBUTING.en.md) · [Report a vulnerability](translations/SECURITY.en.md)

![Public repositories grouped by task](docs/diagrams/projects.en.png)

## Update the guides

The [organization profile](profile/README.en.md) lives in `profile/`. Add new public repositories to both languages of `docs/projects.*.md` and `docs/diagrams/projects.*.mmd`. Include a concrete example of how to use the project. Update `docs/workflows.*.md` and the relevant diagrams when files or call sequences change.

Use the [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli) to render each edited source to a PNG with the same base name. For example, to rebuild the English overview, run the following command.

```sh
mmdc -i docs/diagrams/projects.en.mmd -o docs/diagrams/projects.en.png -c docs/diagrams/mermaid.json -w 1500 -s 2 -b "#f7fbff"
```

The diagrams were rendered with Mermaid CLI 11.16.0 and a Japanese font. Review source and image together and check that all labels and arrows remain legible. [CI](.github/workflows/community.yml) compares the guides with the public repository list.
