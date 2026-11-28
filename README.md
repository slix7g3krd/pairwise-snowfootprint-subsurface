# pairwise-snowfootprint-subsurface

## 领域

游戏、图形与多媒体

## 主题

雪地足迹压痕与次表面散射

## 说明

足迹方向重投影、细分完成栅栏、压实度散射参数。

初始状态下 `graphics/snow.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
