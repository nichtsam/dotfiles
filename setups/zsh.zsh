#!/usr/bin/env zsh

echo "\n<<< Starting ZSH Setup >>>\n"

ZSH_PATH=/opt/homebrew/bin/zsh

if [[ ! -x $ZSH_PATH ]]; then
  echo "Brew-installed zsh not found: run install again from a new terminal"
  exit 1
fi

if grep -Fxq $ZSH_PATH '/etc/shells'; then
  echo 'Brew-installed zsh already exists in /etc/shells'
else
  echo "Enter superuser (sudo) password to edit /etc/shells"
  echo $ZSH_PATH | sudo tee -a '/etc/shells' >/dev/null
fi

if [[ $(dscl . -read /Users/$USER UserShell) == "UserShell: $ZSH_PATH" ]]; then
  echo 'Login shell is already Brew-installed zsh'
else
  echo "Enter user password to change login shell"
  chsh -s $ZSH_PATH
fi
