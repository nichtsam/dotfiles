require "nvchad.options"

-- add yours here!

local opt = vim.opt

opt.relativenumber = true
opt.wrap = false
opt.sidescroll = 15

local mason_bin = vim.fn.stdpath "data" .. "/mason/bin"
vim.env.PATH = vim.env.PATH:gsub("^" .. vim.pesc(mason_bin) .. ":", "") .. ":" .. mason_bin
