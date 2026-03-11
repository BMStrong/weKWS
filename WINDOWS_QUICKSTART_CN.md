# weKWS（Windows）可执行落地模板

下面内容按你的本地目录写死：

- `D:/2026VitalProject/VoiceAIAssistant/WeKwsTrainingData`
- 关键词：`nihao_xiaotian`

## 1) 数据集目录结构

```text
D:/2026VitalProject/VoiceAIAssistant/WeKwsTrainingData/
├─ wav/
│  ├─ positive/
│  │  ├─ spk01_0001.wav
│  │  └─ ...
│  └─ negative/
│     ├─ noise_0001.wav
│     └─ ...
├─ data/
│  └─ nihao_xiaotian/
│     ├─ train_list.txt   # 脚本自动生成
│     ├─ dev_list.txt     # 脚本自动生成
│     └─ test_list.txt    # 脚本自动生成
└─ exp/
   └─ nihao_xiaotian/     # 训练输出目录
```

## 2) 可执行数据清单生成脚本

文件：`tools/gen_wekws_manifest_windows.py`

运行：

```bat
python tools\gen_wekws_manifest_windows.py
```

生成格式（每行）：

```text
绝对音频路径 标签
```

示例：

```text
D:/2026VitalProject/VoiceAIAssistant/WeKwsTrainingData/wav/positive/spk01_0001.wav 1
D:/2026VitalProject/VoiceAIAssistant/WeKwsTrainingData/wav/negative/noise_0001.wav 0
```

## 3) YAML 配置文件

文件：`configs/nihao_xiaotian_windows.yaml`

已写死：

- `exp_dir`
- `train_data`
- `dev_data`
- `test_data`
- 你的模型与训练参数（TCN/adam/lr=1e-3/max_epoch=80 等）

## 4) Windows 训练/评估命令模板

文件：`scripts/train_eval_windows_template.bat`

使用方式：

1. 把 `WKWS_REPO` 改成你本地 weKWS 仓库路径（默认已给示例）
2. 双击运行或在 `cmd` 执行：

```bat
scripts\train_eval_windows_template.bat
```

该脚本会依次执行：

1. 生成 train/dev/test 清单
2. 训练（自动尝试不同版本中常见的 `train.py` 路径）
3. 评估打分（自动尝试 `score.py`）
4. 阈值扫描（若存在 `threshold_sweep.py`）

> 注意：不同 weKWS 版本脚本名可能不同。模板已做存在性判断，若命令不存在会打印错误/警告并提示你替换成当前版本的实际入口。
