local nvlint = require "lint"

nvlint.linters_by_ft = {
  go = { "golangcilint" },
  solidity = { "solhint" },
  python = { "ruff" },
}

-- JS/TS runs whichever of biome and eslint the project has a config for
local js_fts = { "javascript", "javascriptreact", "typescript", "typescriptreact" }
local biome_configs = { "biome.json", "biome.jsonc" }
local eslint_configs = {
  "eslint.config.js",
  "eslint.config.mjs",
  "eslint.config.cjs",
  "eslint.config.ts",
  "eslint.config.mts",
  "eslint.config.cts",
  ".eslintrc.js",
  ".eslintrc.cjs",
  ".eslintrc.json",
  ".eslintrc.yaml",
  ".eslintrc.yml",
  ".eslintrc",
}

local function js_linters(bufnr)
  local names = {}
  if vim.fs.root(bufnr, biome_configs) then
    table.insert(names, "biomejs")
  end
  if vim.fs.root(bufnr, eslint_configs) then
    table.insert(names, "eslint")
  end
  return names
end

local group = vim.api.nvim_create_augroup("Lint", { clear = true })
vim.api.nvim_create_autocmd({ "BufWritePost" }, {
  group = group,
  callback = function(args)
    local names = vim.tbl_contains(js_fts, vim.bo[args.buf].filetype) and js_linters(args.buf) or nil
    nvlint.try_lint(names, { ignore_errors = true })
  end,
})
