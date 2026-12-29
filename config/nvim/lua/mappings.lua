require "nvchad.mappings"

vim.keymap.del("n", "<leader>h")
vim.keymap.del("n", "<leader>v")
vim.keymap.del({ "n", "t" }, "<A-h>")
vim.keymap.del({ "n", "t" }, "<A-i>")
vim.keymap.del({ "n", "t" }, "<A-v>")

-- add yours here

local map = vim.keymap.set

map("n", ";", ":", { desc = "CMD enter command mode" })
map("i", "jk", "<ESC>")

map("n", "<leader>ca", vim.lsp.buf.code_action, { desc = "Code Action" })
map("n", "<leader>lf", vim.diagnostic.open_float, { desc = "Show diagnostics under the cursor" })
map("n", "<leader>X", function()
  require("nvchad.tabufline").closeAllBufs()
end, { desc = "buffer close all" })
