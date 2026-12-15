return {
  {
    "yetone/avante.nvim",
    event = "VeryLazy",
    version = false,
    build = "make",
    dependencies = {
      "nvim-treesitter/nvim-treesitter",
      "nvim-lua/plenary.nvim",
      "MunifTanjim/nui.nvim",
    },
    opts = {
      provider = "ollama",
      providers = {
        ollama = {
          endpoint = "http://127.0.0.1:11434",
          model = "qwen3-coder:30b",
          timeout = 60000,
          extra_request_body = {
            options = {
              num_ctx = 32768,
              keep_alive = "5m",
            },
          },
        },
        -- switch with :AvanteSwitchProvider ollama_qwen36
        ollama_qwen36 = {
          __inherited_from = "ollama",
          endpoint = "http://127.0.0.1:11434",
          model = "qwen3.6:27b",
          timeout = 60000,
          extra_request_body = {
            options = {
              num_ctx = 16384,
              keep_alive = "5m",
            },
          },
        },
      },
    },
  },
}
