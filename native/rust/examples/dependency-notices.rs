//! Reproduce the license compendium from the exact packages in Cargo.lock.
use anyhow::{Context, Result, ensure};
use serde_json::Value;
use std::{
    collections::{BTreeMap, BTreeSet},
    env, fs,
    path::{Path, PathBuf},
    process::Command,
};

fn notice_files(root: &Path, dir: &Path, out: &mut BTreeSet<PathBuf>) -> Result<()> {
    for entry in fs::read_dir(dir)? {
        let entry = entry?;
        let path = entry.path();
        let ty = entry.file_type()?;
        if ty.is_dir() {
            notice_files(root, &path, out)?;
        } else if ty.is_file() {
            let name = entry.file_name().to_string_lossy().to_ascii_lowercase();
            let terms = [
                "license",
                "licence",
                "copying",
                "copyright",
                "notice",
                "unlicense",
            ];
            if terms.iter().any(|prefix| {
                name == *prefix
                    || name
                        .strip_prefix(prefix)
                        .is_some_and(|s| s.starts_with(['-', '.', '_']))
            }) {
                out.insert(path.strip_prefix(root)?.to_owned());
            }
        }
    }
    Ok(())
}

fn main() -> Result<()> {
    let metadata = Command::new(env::var("CARGO").unwrap_or_else(|_| "cargo".into()))
        .args(["metadata", "--locked", "--offline", "--format-version", "1"])
        .output()?;
    ensure!(
        metadata.status.success(),
        "cargo metadata failed. First fetch all packages with cargo fetch --locked."
    );
    let doc: Value = serde_json::from_slice(&metadata.stdout)?;
    let mut packages = Vec::new();
    let mut texts = BTreeMap::<String, Vec<String>>::new();
    for pkg in doc["packages"].as_array().context("missing packages")? {
        if pkg["source"].is_null() {
            continue;
        }
        let name = pkg["name"].as_str().context("package name")?;
        let version = pkg["version"].as_str().context("package version")?;
        let id = format!("{name} {version}");
        let root = Path::new(
            pkg["manifest_path"]
                .as_str()
                .context("missing package manifest")?,
        )
        .parent()
        .context("crate root")?;
        let spdx = pkg["license"]
            .as_str()
            .unwrap_or("see supplied license file");
        let upstream = pkg["repository"].as_str().unwrap_or("");
        packages.push(format!("{id} | {spdx} | {upstream}"));
        let mut files = BTreeSet::new();
        notice_files(root, root, &mut files)?;
        if let Some(path) = pkg["license_file"].as_str() {
            files.insert(PathBuf::from(path));
        }
        if name == "r-efi" {
            files.insert(PathBuf::from("AUTHORS"));
        }
        for path in &files {
            let content = fs::read_to_string(root.join(path))
                .with_context(|| format!("{id}/{}", path.display()))?;
            texts
                .entry(content)
                .or_default()
                .push(format!("{id} / {}", path.display()));
        }
        // yasna publishes its license declaration in headers of the source distribution.
        if name == "yasna" {
            let text = fs::read_to_string(root.join("src/lib.rs"))?;
            let header = text
                .lines()
                .take_while(|l| l.starts_with("//"))
                .collect::<Vec<_>>()
                .join("\n");
            ensure!(
                header.contains("Copyright") && header.contains("Apache"),
                "yasna license header changed"
            );
            texts
                .entry(header + "\n")
                .or_default()
                .push(format!("{id} / src/lib.rs (license header)"));
        } else {
            ensure!(!files.is_empty(), "missing notices for {id}");
        }
    }
    packages.sort();
    println!(
        "Cessatio for Rust — third-party notices\n\nThe Cargo.lock package index includes build and target-specific dependencies. License expressions and repository locations come from the locked crates. Identical notice texts are grouped under their original crate paths. The Rust toolchain distributes its standard-library notices in share/doc/rust/COPYRIGHT-library.html. Guest operating-system components have separate upstream notices.\n\nPackage and version | Declared license | Upstream repository\n"
    );
    for line in packages {
        println!("{line}");
    }
    let mut sections: Vec<_> = texts
        .into_iter()
        .map(|(text, mut sources)| {
            sources.sort();
            (sources, text)
        })
        .collect();
    sections.sort_by(|a, b| a.0.cmp(&b.0));
    for (sources, text) in sections {
        println!(
            "\n{}\n{}\n\n{}",
            "=".repeat(72),
            sources.join("\n"),
            text.trim_end()
        );
    }
    Ok(())
}
