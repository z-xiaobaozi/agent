import struct
from collections import defaultdict

# 每个字段定义：bit长度 + 枚举说明（示例）
L0_FILELDS = [
  ("LOC", 4),        # 房间位置
  ("ZONE", 6),       # 区域位置
  ("TIME_BKT", 2),   # 时间段
  ("SUBJ_TYPE", 4),  # 主体类型
  ("ACT", 6),        # 动作
  ("PET_TYPE", 2),   # 宠物
  ("AUDIO_EVT", 3),  # 声音事件
  ("RISK", 2),       # 风险等级
  ("LIGHT", 2),      # 光照
  ("DUR_BKT", 3),    # 时长桶
]

CODEBOOK = {
  "LOC": {"ENTRY": 1, "LIVING": 2, "KITCHEN": 3},
  "ZONE": {"DOOR": 1, "TABLE": 4, "WINDOW": 3},
  "TIME_BKT": {"MORNING": 1, "EVENING": 3},
  "SUBJ_TYPE": {"MALE": 1, "FEMALE": 2},
  "ACT": {"IDLE": 0, "DELIVER": 21, "SLEEP": 32},
  "PET_TYPE": {"NONE": 0, "CAT": 1, "DOG": 2},
  "AUDIO_EVT": {"NONE": 0, "DOORBELL": 1},
  "RISK": {"NORMAL": 0, "WARN": 1},
  "LIGHT": {"LOW": 0, "NORMAL": 1, "BRIGHT": 2},
  "DUR_BKT": {"SHORT": 1, "LONG": 3},
}

####### 编码 ########
def encode_l0(json_l0):
  """输入json格式的l0, 输出一个64-bit整数编码"""
  bit_pos = 64
  code = 0
  for field,width in L0_FILELDS:
    bit_pos -= width
    val = json_l0.get(field, 0)
    code |=(val & ((1 << width)-1))<<bit_pos
  return code

######### 解码 ##########
def decode_l0(code):
  """
    输入：64-bit 整数编码
    输出：解码为json
  """
  bit_pos = 64
  res = {}
  for field, width in L0_FILELDS:
    bit_pos -= width
    mask = (1 << width) - 1
    res[field] = (code >> bit_pos) & mask

  return res

########  倒排索引生成 #############
def build_inverted_index(dataset):
  index = defaultdict(list)
  for clip_id, l0 in dataset:
    for field, val in l0.items():
      index[f"{field}:{val}"].append(clip_id)
  return index

########## 查询 ########
def query(index, **kwargs):
  """
    多条件查询，例如：query(ACT=21, PET_TYPE=1)
  """
  sets = []
  for k, v in kwargs.items():
    key = f"{k}:{v}"
    if key in index:
      sets.append(set(index[key]))
    else:
      return []
  return list(set.intersection(*sets)) if sets else []

########## 示例数据 #########
dataset = [
  ("clip_001", {"LOC": 1, "ZONE": 1, "TIME_BKT": 3, "SUBJ_TYPE": 1, "ACT": 21, "PET_TYPE": 1, "AUDIO_EVT": 1}),
  ("clip_002", {"LOC": 2, "ZONE": 4, "TIME_BKT": 3, "SUBJ_TYPE": 2, "ACT": 0, "PET_TYPE": 0, "AUDIO_EVT": 0}),
  ("clip_003", {"LOC": 1, "ZONE": 1, "TIME_BKT": 1, "SUBJ_TYPE": 1, "ACT": 32, "PET_TYPE": 0, "AUDIO_EVT": 0}),
]

binary_store = []
for clip_id, l0 in dataset:
  print(l0, 'lllllll', clip_id)
  code = encode_l0(l0)
  binary_store.append((clip_id, code))
  print(f"{clip_id} 编码结果： {bin(code)}")
  res = decode_l0(code)
  print(f"{clip_id} 解码结果：{res}")

index = build_inverted_index(dataset)
# print("\n倒排索引：")
for k, v in index.items():
  print(f"{k}: {v}")

print("\n查询示例：门口快递员(ACT=21)且有猫(PET_TYPE=1)")
hits = query(index, ACT=21, PET_TYPE=1)
print("命中片段：", hits)

print("\n解码结果：")
for clip_id, code in binary_store:
  print(clip_id, decode_l0(code))