#!/usr/bin/env zsh

RUSTUP=~/.cargo/bin/rustup

if [[ ! -x $RUSTUP ]]; then
  echo "rustup doesn't exist, continuing with install"
  curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y --no-modify-path
fi

[[ $($RUSTUP default 2>/dev/null) == stable-* ]] || $RUSTUP -q default stable
$RUSTUP -q component add --toolchain stable rust-analyzer
