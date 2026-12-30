# dotfiles

## Installation

1. `xcode-select --install` (Command Line Tools are required for Git and Homebrew)
2. get your ssh together.
3. `git clone --recursive git@github.com:nichtsam/dotfiles.git ~/.dotfiles`
4. `~/.dotfiles/install`
5. On a fresh machine, open a new terminal and run `~/.dotfiles/install` again. The first run installs Homebrew, and only a new login shell picks up its PATH from `~/.zprofile`.
