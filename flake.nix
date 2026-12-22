{
  description = "Blogicum development environment";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = import nixpkgs { inherit system; };
        python = pkgs.python312;
      in
      {
        devShells.default = pkgs.mkShell {
          buildInputs = [
            python
            pkgs.zsh
          ];

          shellHook = ''
            ROOT="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
            if [ ! -d "$ROOT/.venv" ]; then
              ${python}/bin/python -m venv "$ROOT/.venv"
            fi
            . "$ROOT/.venv/bin/activate"
            if ! python -c "import django" >/dev/null 2>&1; then
              python -m pip install --quiet -r "$ROOT/requirements.txt"
            fi
            echo "Blogicum environment ready. Run: python blogicum/manage.py migrate"
            if [[ $- == *i* ]]; then
              unset PS1
              export SHELL="$(command -v zsh)"
              export ZSH_ORIG_ZDOTDIR="${ZDOTDIR:-$HOME}"
              ZDOTDIR="$(mktemp -d)"
              export ZDOTDIR
              if [[ -f "$ZSH_ORIG_ZDOTDIR/.zshenv" ]]; then
                ln -s "$ZSH_ORIG_ZDOTDIR/.zshenv" "$ZDOTDIR/.zshenv"
              fi
              cat > "$ZDOTDIR/.zshrc" <<'EOF'
if [[ -n "$ZSH_ORIG_ZDOTDIR" && -f "$ZSH_ORIG_ZDOTDIR/.zshrc" ]]; then
  source "$ZSH_ORIG_ZDOTDIR/.zshrc"
fi
_blogicum_prompt() { PROMPT='(virtenv) %1~ %# '; }
autoload -Uz add-zsh-hook
add-zsh-hook precmd _blogicum_prompt
PROMPT='(virtenv) %1~ %# '
EOF
              exec zsh -i
            fi
          '';
        };
      });
}
