-- This file needs to have same structure as nvconfig.lua
-- https://github.com/NvChad/ui/blob/v3.0/lua/nvconfig.lua
-- Please read that file to know all available options :(

---@type ChadrcConfig
local M = {}

M.base46 = {
  theme = "onedark",
}

M.mason = {
  -- MasonInstallAll derives packages from the enabled servers through a
  -- name table that has no entry for tombi.
  pkgs = { "tombi" },
}

return M
