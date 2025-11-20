import os
import pickle
import numpy as np

def load_pickle(pickle_path):
    """读取 pickle 文件"""
    with open(pickle_path, 'rb') as f:
        data = pickle.load(f)
    return data

def print_pickle_info(pickle_path):
    """打印 pickle 文件中的内容概要"""
    data = load_pickle(pickle_path)
    
    print(f"Loaded pickle file: {pickle_path}\n")
    
    for key, value in data.items():
        if isinstance(value, np.ndarray):
            print(f"{key}: numpy array, shape = {value.shape}, dtype = {value.dtype}")
        elif isinstance(value, list):
            print(f"{key}: list, length = {len(value)}")
        elif isinstance(value, str):
            print(f"{key}: string, value = {value}")
        else:
            print(f"{key}: {type(value)}, value = {value}")

if __name__ == "__main__":
    # 这里改成你的 pickle 文件路径
    pickle_dir = "/root/shared-nvme/Fish_video_dataset/Fish_video_1/0/train"
    pickle_files = [f for f in os.listdir(pickle_dir) if f.endswith(".pkl")]

    for pf in pickle_files:
        pf_path = os.path.join(pickle_dir, pf)
        print_pickle_info(pf_path)
        print("="*50)
