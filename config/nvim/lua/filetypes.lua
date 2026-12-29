vim.filetype.add {
  pattern = {
    ["%.dev%.vars"] = "env",
    ["%.dev%.vars%..+"] = "env",
  },
}
