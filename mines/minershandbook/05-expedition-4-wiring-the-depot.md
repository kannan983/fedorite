# 05 · Expedition 4 — Wiring the Depot into the Expedition Kit

> *A supply chain isn't real until the factory eats its own ingots. This expedition closed the loop: the ISO is now built from the very depot it ships — and we forged a new tool that reached users the instant we added it.*

---

## 🧠 Mental model for this expedition

Until now, the **depot** (our COPR repo) and the **expedition kit** (the ISO) were separate. Closing the loop means the ISO's build *consumes* the depot — it enables our repo and installs our tool-belt during its own assembly.

```
            ┌──────────── our depot (COPR) ────────────┐
            │   sqlmap · dalfox · fedorite-tools-web    │
            └───────────────────┬──────────────────────┘
                                │ %post: dnf copr enable + install
                                ▼
                       the ISO is built FROM it
```

> **🔗 Analogy:** A bakery that finally bakes its café's bread *from its own flour mill*, instead of buying flour elsewhere. The mill (depot) and the café (ISO) become one business. That's vertical integration — the mark of a real operation.

---

## The GROW for Expedition 4

- **G — Goal:** Make the ISO ship with our repo pre-wired and tools from our own forge; and prove "add a tool once → everyone gets it."
- **R — Result:** An ISO whose `%post` installs `fedorite-release` + `fedorite-tools-web` from COPR; plus a newly-forged tool (`dalfox`) that flowed to users via `dnf upgrade`.
- **O — Objective:** dalfox turned out to be Rust (not Go); COPR build chroots have no network by default. Both handled.
- **W — Writing:** Loop closed and verified end-to-end.

---

## Part 1 — Wiring the depot into the blueprint

We changed the Kickstart's `%post` to pull tools from our depot instead of listing them inline:

```kickstart
%packages
dnf-plugins-core          # so %post can run `dnf copr enable`
# (web tools are NOT listed here — they come from our depot)
%end

%post
dnf -y install dnf-plugins-core
dnf -y copr enable kannan-08/fedorite-tools
dnf -y install fedorite-release fedorite-tools-web
%end
```

**Why `%post` and not `%packages`?** Same lesson as Expedition 2 (Mental Model #3): the build's *prep kitchen* (`%packages` depsolve) doesn't honor extra repos under `livemedia-creator`, but the *finishing kitchen* (`%post`, a real chroot with network) does. So depot installs happen in `%post`.

**The proof** — from the build's own `%post` log:
```
Enabling a Copr repository...
Installing:
  fedorite-release    ← copr:...:kannan-08:fedorite-tools
  fedorite-tools-web  ← copr:...:kannan-08:fedorite-tools
  sqlmap (dependency) ← copr:...:kannan-08:fedorite-tools   (GPG-verified)
Complete!
```
The ISO was assembled from our own signed depot. Loop closed.

---

## Part 2 — Forging a new tool (`dalfox`), and two honest cracks

We set out to package `dalfox` (an XSS scanner) as our second tool. Two surprises — both good lessons.

### 🪨 Crack #1 — "dalfox is a Go tool." It isn't anymore.
Our notes said Go. The *actual source* (always check the rock, not the note) showed **dalfox v3 was rewritten in Rust** — 158 `.rs` files, edition 2024, `rustc ≥ 1.93`. Fedora 44 ships Rust 1.96, so it builds. It uses **rustls + ring** (pure-Rust TLS) → no OpenSSL dependency, just a C compiler.

> **Lesson:** assumptions drift; the source doesn't lie. *Verify on the real box* is not a slogan — it just saved us from a broken recipe.

### 🪨 Crack #2 — COPR build chroots have no network.
Our first COPR build failed: `cargo` couldn't download the `aes` crate (`curl failed`). Build environments are **sealed** by default (no internet), for reproducibility and security.

Two ways to fix it:
- **Vendor the dependencies** — bundle every crate into the source so no download is needed (hermetic, the gold standard; what Fedora's official packages do).
- **Enable network for the COPR project** — `copr-cli modify fedorite-tools --enable-net on` (a supported toggle).

We took the pragmatic, legitimate path now (**enable net**) and noted **vendoring as the eventual hardening step**.

> **🔗 Analogy:** The forge was sealed shut so no smuggled ore sneaks in. Vendoring = *bring all your ore inside before sealing the door*. Enabling net = *cut a supervised hatch in the wall*. Both work; the sealed-with-your-own-ore version is sturdier.

### The recipe (Rust = Model C, compiled binary)
```spec
BuildRequires: cargo
BuildRequires: gcc            # for the `ring` crate's C/asm
%global debug_package %{nil}
%build
cargo build --release --locked
%install
install -Dpm0755 target/release/dalfox %{buildroot}%{_bindir}/dalfox
```

---

## Part 3 — The headline promise, proven

We added one line to the tool-belt and bumped its version:
```spec
# fedorite-tools-web 1.0 → 1.1
Requires: dalfox
```
Pushed to COPR. Then, on an existing machine:
```bash
sudo dnf upgrade --refresh fedorite-tools-web
#   Upgrading: fedorite-tools-web 1.0 → 1.1
#   Installing dependency: dalfox-3.1.0  ← copr:...:kannan-08:fedorite-tools
dalfox version  →  "Dalfox v3.1.0"
```
**One edit at HQ; the tool appeared on the user's machine on the next upgrade.** That is the entire point of running a depot.

---

## The lessons from Expedition 4

> 1. **A supply chain becomes real when the product is built from it** — the ISO now eats its own ingots.
> 2. **Verify the source, not the label** — dalfox-is-Rust would have wasted a build.
> 3. **Build environments are sealed** — feed them vendored deps (best) or open a supervised hatch (`--enable-net`).
> 4. **The meta-package is the lever** — one `Requires:` line + a version bump moves a tool to every machine.

Next: harden the forge (vendoring), package the recon tool-belt, and begin the 3-month daily-driver test.
