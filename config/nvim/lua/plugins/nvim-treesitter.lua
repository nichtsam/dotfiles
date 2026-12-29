return {
  "nvim-treesitter/nvim-treesitter",
  lazy = false,
  opts = {
    ensure_installed = {
      -- defaults
      "vim",
      "vimdoc",
      "lua",

      -- shell
      "bash",

      -- web dev
      "html",
      "css",
      "javascript",
      "typescript",
      "tsx",
      "json",
      "yaml",

      -- rust
      "rust",
      "toml",

      -- python
      "python",

      -- markdown
      "markdown",
      "markdown_inline",

      "terraform",
    },
  },
}
