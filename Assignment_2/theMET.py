import requests
import json
import time

# MET API 基础 URL
BASE_URL = "https://collectionapi.metmuseum.org/public/collection/v1"

def get_object_ids(limit=1000, step=500):
    """获取艺术品 ID 列表 - 均匀分散采样"""
    import random
    url = f"{BASE_URL}/objects"
    response = requests.get(url)
    data = response.json()
    all_ids = data['objectIDs']
    
    # 从整个列表中均匀采样，而不是从前面集中采样
    # 这样能获得更diverse的部门
    sampled = []
    total = len(all_ids)
    indices = list(range(0, total, step))
    random.shuffle(indices)
    
    for i in indices[:limit]:
        if i < total:
            sampled.append(all_ids[i])
    
    return sampled[:limit]

def get_object_details(object_id):
    """获取单个艺术品的详细信息"""
    url = f"{BASE_URL}/objects/{object_id}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        else:
            return None
    except Exception as e:
        print(f"Error fetching object {object_id}: {e}")
        return None

def main():
    print("正在获取 MET 艺术品 ID...")
    object_ids = get_object_ids(1000)  # 获取1000个作品
    print(f"获取到 {len(object_ids)} 个艺术品 ID")
    
    artworks = []
    
    print("\n正在获取艺术品详细信息...")
    for i, obj_id in enumerate(object_ids):
        print(f"进度: {i+1}/{len(object_ids)}", end="\r")
        
        details = get_object_details(obj_id)
        if details:
            artworks.append(details)
        
        # 避免请求太快，稍微延迟一下
        time.sleep(0.1)
    
    print(f"\n\n成功获取 {len(artworks)} 件艺术品信息")
    
    # 保存完整数据
    with open("met_diverse_1000.json", "w", encoding="utf-8") as f:
        json.dump(artworks, f, indent=2, ensure_ascii=False)
    
    print("\n完整数据已保存到: met_diverse_1000.json")
    
    # 分析数据结构 - 看看有哪些可用字段
    if artworks:
        print("\n=== 数据结构示例 ===")
        sample = artworks[0]
        print("\n可用字段:")
        for key in sample.keys():
            value = sample[key]
            if value:  # 只显示有值的字段
                print(f"  {key}: {value if len(str(value)) < 100 else str(value)[:100] + '...'}")
        
        # 统计各个分类维度的数据可用性
        print("\n\n=== 数据可用性统计 ===")
        fields = {
            "artistDisplayName": "艺术家",
            "culture": "文化/地区",
            "period": "时期",
            "medium": "媒介",
            "department": "部门",
            "title": "标题",
            "tags": "标签"
        }
        
        for field, name in fields.items():
            count = sum(1 for art in artworks if art.get(field))
            percentage = (count / len(artworks)) * 100
            print(f"{name} ({field}): {count}/{len(artworks)} ({percentage:.1f}%)")
    
    print("\n\n数据探索完成！请查看 met_artworks_full.json 文件")

if __name__ == "__main__":
    main()