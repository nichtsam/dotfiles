-- Python projects with ty in their venv get that ty in place of pyright,
-- so the editor runs the same checker and version as `uv run ty check`.
local function ty_root(bufnr)
  local root = vim.fs.root(bufnr, ".venv")
  if root and vim.fn.executable(root .. "/.venv/bin/ty") == 1 then
    return root
  end
end

return {
  {
    "neovim/nvim-lspconfig",
    config = function()
      require("nvchad.configs.lspconfig").defaults()

      local servers = {
        -- Web
        html = {},
        cssls = {},
        tailwindcss = {
          settings = {
            tailwindCSS = {
              experimental = {
                classRegex = {
                  { "cva\\(([^)]*)\\)", "[\"'`]([^\"'`]*).*?[\"'`]" },
                  { "cx\\(([^)]*)\\)", "(?:'|\"|`)([^']*)(?:'|\"|`)" },
                },
              },
            },
          },
        },
        jsonls = {
          settings = {
            json = {
              schemas = require("schemastore").json.schemas(),
              validate = { enable = true },
            },
          },
        },
        yamlls = {
          settings = {
            yaml = {
              schemaStore = {
                -- You must disable built-in schemaStore support if you want to use
                -- this plugin and its advanced options like `ignore`.
                enable = false,
                -- Avoid TypeError: Cannot read properties of undefined (reading 'length')
                url = "",
              },
              schemas = require("schemastore").yaml.schemas(),
            },
          },
        },
        ts_ls = {},
        biome = {},
        eslint = {},
        -- Rust
        rust_analyzer = {},
        taplo = {},
        -- Python
        pyright = {
          root_dir = function(bufnr, on_dir)
            if not ty_root(bufnr) then
              on_dir(vim.fs.root(bufnr, vim.lsp.config.pyright.root_markers))
            end
          end,
        },
        ty = {
          root_dir = function(bufnr, on_dir)
            local root = ty_root(bufnr)
            if root then
              on_dir(root)
            end
          end,
          cmd = function(dispatchers, config)
            return vim.lsp.rpc.start({ config.root_dir .. "/.venv/bin/ty", "server" }, dispatchers)
          end,
        },
        ruff = {},
        -- Terraform
        terraformls = {
          cmd = { "terraform-ls", "serve", "-log-file=/dev/null" },
        },
      }

      for name, opts in pairs(servers) do
        vim.lsp.config(name, opts)
        vim.lsp.enable(name)
      end

      vim.lsp.document_color.enable(false)
    end,
  },

  { "b0o/schemastore.nvim" },

  {
    "antosha417/nvim-lsp-file-operations",
    config = true,
    event = "User FilePost",
    dependencies = {
      "nvim-lua/plenary.nvim",
      "nvim-tree/nvim-tree.lua",
    },
  },
}
