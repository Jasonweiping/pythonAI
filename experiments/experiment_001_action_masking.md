# Experiment 001 — Q-learning vs Action Masking

**Project:** AURORA — MazeAI v1.0

**Research Question:** Does Action Masking improve the learning efficiency of Q-learning?

### 1. 实验方法

使用同一张13×13迷宫，比较普通 Tabular Q-learning 与加入 Action Masking 的 Q-learning。

- 随机种子：0–9，共10组。
- 训练轮数：100轮和1000轮。
- 每轮最大行动次数：200步。
- 每个训练完成的模型独立评估20次。
- 评估期间关闭 epsilon 探索，不更新 Q-table。

### 2. 实验结果

| 指标 | Q-learning | Action Masking |
|---|---:|---:|
| 前100轮平均训练成功率 | 17.9% | 21.9% |
| 训练100轮后的评估成功率 | 0% | 0% |
| 训练1000轮后的评估成功率 | 100% | 100% |

### 3. 研究结论

Action Masking 在本次实验中提高了早期训练成功率，但两个算法在训练100轮后均无法在评估中成功通关。

经过1000轮训练，两种算法均达到100%的评估成功率。

实验表明，训练过程中的成功不一定意味着模型已经获得稳定的决策策略。

### 4. 研究局限性

本次实验仅使用一张固定迷宫、固定起点和一组超参数。

因此，实验结果不能直接推广到其他环境。

此外，尚未确定两种算法分别需要多少轮训练才能首次稳定通关。

### 5. 最终状态

MazeAI v1.0 的核心开发和初步对照实验完成。