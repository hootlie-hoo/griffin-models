# griffin-models

A copy of open-weight model files that [Griffin](https://github.com/hootlie-hoo/griffin)'s on-device coach can download when Hugging Face is out of reach.

| Folder | Source |
|---|---|
| `Qwen3-1.7B-q4f16_1-MLC` | https://huggingface.co/mlc-ai/Qwen3-1.7B-q4f16_1-MLC |
| `Qwen3-1.7B-q4f32_1-MLC` | https://huggingface.co/mlc-ai/Qwen3-1.7B-q4f32_1-MLC |
| `Qwen3-0.6B-q4f16_1-MLC` | https://huggingface.co/mlc-ai/Qwen3-0.6B-q4f16_1-MLC |
| `Qwen3-0.6B-q4f32_1-MLC` | https://huggingface.co/mlc-ai/Qwen3-0.6B-q4f32_1-MLC |
| `Qwen3-0.6B-Q4_K_M-GGUF` | https://huggingface.co/unsloth/Qwen3-0.6B-GGUF |
| `Qwen3-1.7B-Q4_K_M-GGUF` | https://huggingface.co/unsloth/Qwen3-1.7B-GGUF |
| `Qwen3.5-2B-Q4_K_M-GGUF` | https://huggingface.co/unsloth/Qwen3.5-2B-GGUF |

Qwen3 is made by the Qwen team (https://huggingface.co/Qwen) and licensed under Apache-2.0; see `LICENSE`. The quantized builds are by the MLC project (`-MLC`) and Unsloth (`-GGUF`). The only change here: a file over 90 MB is cut into `.part0`, `.part1`, ... because GitHub does not take files over 100 MB. Joined in order they are the original file.

Each folder has a `manifest.json` with the source revision and the size and SHA-256 of every original file. `copy.py` made the copy (workflow "Copy models") and checks the large files against the hashes Hugging Face publishes.
