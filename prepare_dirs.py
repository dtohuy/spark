import os

BASE_DIR = "/Users/kiya/Documents/Workstation/open-source/spark"

paths = [
    ("mllib/src/main/scala/org/apache/spark/mllib", "memo/mllib-source-readmes/mllib"),
    ("mllib/src/main/scala/org/apache/spark/ml", "memo/mllib-source-readmes/ml"),
    ("mllib-local/src/main/scala/org/apache/spark/ml/linalg", "memo/mllib-source-readmes/mllib-local/linalg"),
    ("streaming/src/main/scala/org/apache/spark/streaming", "memo/streaming-source-readmes/streaming"),
    ("graphx/src/main/scala/org/apache/spark/graphx", "memo/graphx-source-readmes/graphx")
]

for source_path, target_path in paths:
    os.makedirs(os.path.join(BASE_DIR, target_path), exist_ok=True)