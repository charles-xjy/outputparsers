import os
api_key = os.getenv("ZHIPUAI_API_KEY")
if api_key:
    print("密钥存在，前5位：", api_key[:5])
else:
    print("Python 未读取到 ZHIPUAI_API_KEY")


    
import torch

print(torch.cuda.is_available())