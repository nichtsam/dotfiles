return {
  defaults = { lazy = true },
  install = { colorscheme = { "nvchad" } },
  -- No plugin needs luarocks; without this, :checkhealth lazy asks for Lua 5.1.
  rocks = { enabled = false },

  ui = {
    icons = {
      ft = "",
      lazy = "󰂠 ",
      loaded = "",
      not_loaded = "",
    },
  },

  performance = {
    rtp = {
      disabled_plugins = {
        "gzip",
        "matchit",
        "netrwPlugin",
        "rplugin",
        "tarPlugin",
        "tutor",
        "zipPlugin",
      },
    },
  },
}
