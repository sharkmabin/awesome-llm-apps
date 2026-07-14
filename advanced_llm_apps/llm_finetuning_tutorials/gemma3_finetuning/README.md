## 🦥 使用 Unsloth Finetune Gemma 3（简单 4-bit LoRA）

这是一个使用 Unsloth、4-bit loading + LoRA 来 finetune Google 的 Gemma 3 Instruct models 的最小示例。它小巧、易读，并且可以在 CUDA GPU 上运行。

- **Models**: 270M, 1B, 4B, 12B, 27B
- **Dataset**: FineTome-100k（ShareGPT-style 多轮聊天）
- **Method**: 参数高效 LoRA（不是 full FT）

参考：Unsloth 的 Gemma 3 notes：[unsloth.ai/blog/gemma3](https://unsloth.ai/blog/gemma3)

### 安装

```bash
pip install -r requirements.txt
# or latest Unsloth per their guidance
pip install --upgrade --force-reinstall --no-cache-dir unsloth unsloth_zoo
```

### 运行

```bash
python finetune_gemma3.py
```

输出会保存到 `finetuned_model/`。

### 脚本会做什么

1. 通过 Unsloth 的 `FastModel` 以 4-bit quantization 加载 Gemma 3。
2. 将 LoRA adapters 附加到 attention/MLP projections。
3. 通过应用 Gemma 3 chat template 准备 FineTome-100k。
4. 使用 TRL 的 `SFTTrainer` 训练几个 demo steps。
5. 保存 finetuned weights。

### 修改 model 或设置

编辑 `finetune_gemma3.py` 顶部：

- `MODEL_NAME` (e.g., `unsloth/gemma-3-270m-it`, `unsloth/gemma-3-1b-it`)
- `MAX_SEQ_LEN`, `LOAD_IN_4BIT`, `FULL_FINETUNING`

注意：4-bit/8-bit loading 需要 CUDA GPU。在 Mac (M1/M2) 上，请在 CPU/MPS 上不使用 quantization 运行，或使用 GPU 机器。


