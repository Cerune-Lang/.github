# Working across projects

[日本語](workflows.ja.md) · [Projects and commands](projects.en.md) · [Contributing](../translations/CONTRIBUTING.en.md)

## Follow the guides and reports

![Cerune manuals reach readers through the website or Luve. Luve also reads Paletta's Cisa report and the LiseOS boot report.](diagrams/records.en.png)

| Question | Source | Where to look |
| --- | --- | --- |
| How does a command or language feature work? | [Cerune reference](https://github.com/Cerune-Lang/Cerune/tree/master/docs/reference) | Read the [tutorials](https://cerune.hokutaka.dev/en/) or search local manuals with Luve's `cerune_search`. |
| What did the virtual CPU compute? | Paletta's `program.record.json` for [Cisa's cpu.ceru](https://github.com/Cerune-Lang/Cisa/blob/main/src/cpu.ceru) | Open `cerune://evidence/cisa` in Luve to check for 20, 10 and 12. |
| Did the kernel start? | `liseos.entry.json` from the LiseOS boot test | Check `cerune://evidence/liseos` in Luve for arrival at `main`. |

At startup, `luve-evidence` reads the two records and checks the supplied compiler and ELF digests. To repeat a test, [regenerate the reports and restart Luve](https://github.com/Cerune-Lang/Luve/blob/main/README.en.md#read-saved-results).

<a id="verify"></a>

## Compare one array program on six routes

The [example](https://github.com/Cerune-Lang/Paletta/blob/main/examples/array.ceru) has a single string in its array. It prints `["青空"]` and a newline (11 bytes), then stops at `a[1]`. All six routes must agree on the prior output, reason, expression span and NodeId.

![Luve takes a case name and calls Paletta to compare four source routes and two saved programs.](diagrams/verification.en.png)

1. Follow [Luve's setup instructions](https://github.com/Cerune-Lang/Luve/blob/main/README.en.md#run-reviewed-examples) to prepare the pinned Cerune compiler, guides, plan and compiler registration. Start `luve-check`.
2. Call `paletta_cases` over MCP. Names in `image_cases` run on HIR, MIR, SSA and VM, then on saved IR and saved VM instructions.
3. Pass `{"name":"array"}` to `paletta_verify`. Look for `true` in `structuredContent.passed`, then check `stdout_bytes` and `stop` in each of the six rows in `routes`. A failed build sets the route's `stage` to `build`.

The operator selects [`images` in the plan](https://github.com/Cerune-Lang/Paletta/blob/main/examples/plan.json). Each image contains the entire source. Paletta pipes it to the same compiler and returns the comparison over MCP.

## Boot LiseOS

![The default link uses ld.lld. Symnexa CI tests an alternative linker. Limine loads the kernel in QEMU.](diagrams/native.en.png)

The solid arrows show the [LiseOS build](https://github.com/Cerune-Lang/LiseOS/blob/main/scripts/build.sh). The object builder calls the Cerune library to compile `kernel/main.ceru` to `kernel.o`. The default linker is `ld.lld`. The dashed arrows show the experimental linker in [Symnexa CI](https://github.com/Cerune-Lang/Symnexa/blob/main/.github/workflows/ci.yml). After linking, build an ISO, boot it in QEMU and check arrival at `main` with GDB.

## Where to start a change

| Change | Start with | Verify downstream |
| --- | --- | --- |
| Language behavior | Record output and the stop site for a small Cerune program. | Add route comparisons in Parallax or invalid inputs in Fracta. Run the original application again. |
| Test plans and results | Exercise the case and replay its record in Paletta. | Update Luve's `vendor/Paletta` and `Cerune.lock`. Check read permissions and MCP replies. |
| Native instructions | Test instruction and object bytes in Sashimi. | Check the revision in Cerune's `Cargo.toml` and `Cargo.lock`. Execute the result and run the boot test where relevant. |
| Installation and usage | Look up the release in setup-cerune's `kits.json` or the development commit in the relevant CI workflow. | Try the example on that version. Update the Cerune reference in both languages, the website and the guides supplied to Luve. |

Link related pull requests and record the commits you tested. Merge the change that provides the feature first. Retest the consumer with a version that includes that commit so a later reader can reproduce the result.
