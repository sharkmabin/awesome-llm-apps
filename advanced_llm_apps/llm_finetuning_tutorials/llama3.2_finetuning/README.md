## 🦙 用 30 行 Python Finetune Llama 3.2

### 🎓 免费分步教程
**👉 [点击这里查看完整的分步教程](https://www.theunwindai.com/p/fine-tune-llama-3-2-for-free-in-30-lines-of-python-code)，学习如何从零开始构建该应用，并了解详细的代码讲解、说明和最佳实践。**

这个脚本演示如何使用 [Unsloth](https://unsloth.ai/) library finetune Llama 3.2 model，让整个过程简单且快速。你可以在 Google Colab 中免费运行这个示例来 finetune Llama 3.1 1B 和 3B models。

### 功能

- 使用 Unsloth library finetune Llama 3.2 model
- 实现 Low-Rank Adaptation (LoRA)，用于高效 finetuning
- 使用 FineTome-100k dataset 进行训练
- 可针对不同 model sizes（1B 和 3B）配置

### 安装

1. 克隆仓库：

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/llm_finetuning_tutorials/llama3.2_finetuning
```

2. 安装所需依赖：

```bash
pip install -r requirements.txt
```

## 使用

1. 在 Google Colab 或你偏好的 Python 环境中打开脚本。

2. 运行脚本以开始 finetuning 流程：

```bash
# Run the entire script
python finetune_llama3.2.py
```

3. finetuned model 会保存到 "finetuned_model" 目录。

## 工作原理

1. **Model Loading**: 脚本使用 Unsloth 的 FastLanguageModel 加载 Llama 3.2 3B Instruct model。

2. **LoRA Setup**: 将 Low-Rank Adaptation 应用于 model 的特定层，以实现高效 finetuning。

3. **Data Preparation**: 加载 FineTome-100k dataset，并使用 chat template 进行预处理。

4. **Training Configuration**: 脚本使用指定 training arguments 设置 SFTTrainer。

5. **Finetuning**: 在准备好的 dataset 上 finetune model。

6. **Model Saving**: 将 finetuned model 保存到磁盘。

## 配置

你可以在脚本中修改以下参数：

- `model_name`: 对于 1B model，改为 "unsloth/Llama-3.1-1B-Instruct"
- `max_seq_length`: 调整最大序列长度
- `r`: LoRA rank
- `TrainingArguments` 中的 training hyperparameters

## 自定义

- 要使用不同 dataset，请将 `load_dataset` 函数调用替换为你想要的 dataset。
- 调整 LoRA setup 中的 `target_modules`，以 finetune model 的不同层。
- 如果你使用不同的对话格式，请修改 `get_chat_template` 中的 chat template。

## 在 Google Colab 上运行

1. 打开一个新的 Google Colab notebook。
2. 将整个脚本复制到一个 code cell 中。
3. 在开头添加一个 cell 来安装所需 libraries：

```
!pip install torch transformers datasets trl unsloth
```

4. 运行这些 cells 以开始 finetuning 流程。

## 说明

- 该脚本已针对 Google Colab 免费层运行进行了优化，免费层可访问 GPUs。
- finetuning 流程可能需要一些时间，取决于 model size 和可用计算资源。
- 请确保你的 Colab instance 有足够存储空间来保存 finetuned model。
