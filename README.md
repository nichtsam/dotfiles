# dotfiles

## Installation

1. `xcode-select --install` (Command Line Tools are required for Git and Homebrew)
2. Put your SSH key at `~/.ssh/id_ed25519` and add it to GitHub. Git clones over SSH and signs every commit with `~/.ssh/id_ed25519.pub`.
3. Sign in to the App Store. The Brewfile installs Xcode with `mas`, which needs a signed-in Apple Account.
4. `git clone --recursive git@github.com:nichtsam/dotfiles.git ~/.dotfiles`
5. `~/.dotfiles/install`
6. On a fresh machine, open a new terminal and run `~/.dotfiles/install` again. The first run installs Homebrew, and only a new login shell picks up its PATH from `~/.zprofile`, so `brew bundle`, the zsh setup and `mise install` fail until then.
