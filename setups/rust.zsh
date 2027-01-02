#!/usr/bin/env zsh

echo "\n<<< Starting Rust Setup >>>\n"

RUSTUP=~/.cargo/bin/rustup

if [[ -x $RUSTUP ]]; then
  echo "rustup exists, skipping install"
else
  echo "rustup doesn't exist, continuing with install"
  curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y --no-modify-path
fi

$RUSTUP default stable
$RUSTUP component add --toolchain stable rust-analyzer
