import math

def calculate_disk_blocks(size_bytes, block_size=4096):
    # Chia dung lượng cho block_size và làm tròn lên
    return math.ceil(size_bytes / block_size)