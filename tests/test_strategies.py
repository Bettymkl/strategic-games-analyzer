from strategies import GrimTrigger

gt = GrimTrigger()
print(gt.play(None))  # 0
print(gt.play(0))     # 0
print(gt.play(1))     # 0 (triggered)
print(gt.play(0))     # 1
print(gt.play(1))     # 1
