# Public Cerune-Lang repositories

[日本語](projects.ja.md) · [Diagrams and development workflows](workflows.en.md) · [Organization](https://github.com/Cerune-Lang)

Open a project by name for its tools and setup instructions. Run the commands from that repository's root. Substitute your compiler's path for the example path.

![Public repositories grouped by task](diagrams/projects.en.png)

## Language, editing and inspection

| Repository | Purpose | Try it or test a change |
| --- | --- | --- |
| [Cerune](https://github.com/Cerune-Lang/Cerune) | Type-check `.ceru`, run HIR, MIR, SSA or VM, and trace generated code to source expressions | Run `cerune run examples/floating_point.ceru`. Test the compiler with `cargo test --locked --lib`. |
| [Cerune-vscode](https://github.com/Cerune-Lang/Cerune-vscode) | Highlight syntax and insert snippets in VS Code | Open the folder in VS Code, press `F5` and open a `.ceru` file in the new window. |
| [Tint-St](https://github.com/Cerune-Lang/Tint-St) | Compare source, generated code and results in Tint\* | Use the [playground](https://tint.hokutaka.dev/). For the desktop app, run `npm ci` then `npm run tauri dev`. |

## Execution checks

| Repository | Purpose | Try it or test a change |
| --- | --- | --- |
| [Paletta](https://github.com/Cerune-Lang/Paletta) | Verify a registered source and compiler, then record output checks and stop sites | Record `array` from `examples/plan.json` with `verify` and run it again with `replay`. |
| [Luve](https://github.com/Cerune-Lang/Luve) | Search local guides and request a Paletta check by name over MCP | Initialize submodules, start `luve-check` and call `paletta_cases`. |
| [Parallax](https://github.com/Cerune-Lang/Parallax) | Check the result and the first failing expression across routes | Run `python3 scripts/differential.py --binary /path/to/cerune --cases cases` with a local compiler. |
| [Fracta](https://github.com/Cerune-Lang/Fracta) | Check prior output and diagnostics for overflow and invalid input | Inspect the stop in `cerune run cases/checked_overflow.ceru`. Run `python3 -m unittest discover -s tests -v`. |

## Native code and OS

| Repository | Purpose | Try it or test a change |
| --- | --- | --- |
| [Ribune](https://github.com/Cerune-Lang/Ribune) | Compile integer expressions to x86-64 with Ribuné, a compiler written in Cerune | Run `cerune project test --manifest Cerune.toml --tests Cerune.test.toml --allow-read .` to check spans and instructions. |
| [Sashimi](https://github.com/Cerune-Lang/Sashimi) | Encode x86-64 instructions for Cerune and produce assembly, ELF and COFF | Run `cargo run --example typed` to try the instruction API. |
| [Symnexa](https://github.com/Cerune-Lang/Symnexa) | Link ELF64 objects and check LiseOS boot in an experimental CI job | Check linking with `cargo test`. |
| [LiseOS](https://github.com/Cerune-Lang/LiseOS) | Boot a kernel written in Cerune using Limine and QEMU | Run `bash scripts/iso.sh` then `bash scripts/smoke-qemu.sh --report`. |

## Computing and experiments

| Repository | Purpose | Try it or test a change |
| --- | --- | --- |
| [Quantelia](https://github.com/Cerune-Lang/Quantelia) | Compare tensor and numerical calculations across routes | Run `cerune run examples/observable_numerics.ceru` and repeat with `run-vm`. |
| [Nerune](https://github.com/Cerune-Lang/Nerune) | Explore machine learning models and inspect their intermediate representations in Nerune Studio | Start Studio with `cargo run --release --manifest-path tools/nerune_studio/Cargo.toml`. |
| [Cisa](https://github.com/Cerune-Lang/Cisa) | Execute instructions on a virtual CPU written in Cerune and compare results in Paletta | Run `cerune project run cpu --manifest Cerune.toml --allow-read . --route vm`. |

## Apps and games

| Repository | Purpose | Try it or test a change |
| --- | --- | --- |
| [Cordette](https://github.com/Cerune-Lang/Cordette) | Schedule Discord reminders and check channels and mentions with a [Cerune library](https://github.com/Cerune-Lang/Cordette/blob/main/packages/discord/README.en.md) | Run `cerune project run sample --manifest Cerune.toml --allow-read .` with Cerune 0.12.0. The sample works without a bot account. |
| [Repolarium](https://github.com/Cerune-Lang/Repolarium) | Inspect multiple Git worktrees and compare Git CLI with libgit2 | Register a test worktree using `git.windows.example.json` as a guide. Run `node tests/check.cjs`. |
| [stelle](https://github.com/Cerune-Lang/stelle) | Play an RPG whose map and story respond to input | Play with `cerune run src/main.ceru`. Test the browser version with `python3 scripts/check_browser.py --binary cerune`. |
| [Tarot](https://github.com/Cerune-Lang/Tarot) | Draw cards in the web and Windows apps | For the web version run `scripts/build-data.ps1` and `scripts/build-wasm.ps1`, then `npm test`. |

## Guides and setup

| Repository | Purpose | Try it or test a change |
| --- | --- | --- |
| [website](https://github.com/Cerune-Lang/website) | Publish tutorials based on Cerune's reference and examples | Run `npm ci` and `npm run dev`. Stop the server before `npm run verify`. |
| [setup-cerune](https://github.com/Cerune-Lang/setup-cerune) | Check the released kit's SHA-256 and install the CLI in GitHub Actions | Check versions in `kits.json`. Run `node --test test/setup.test.cjs`. |
| [.github](https://github.com/Cerune-Lang/.github) | Maintain this guide, shared contribution policies and issue and PR forms | Follow the [diagram instructions](../README.en.md) to update the maps and tables. |
