import requests
import json
import time
from tqdm import tqdm
import os

class METScraper:
    def __init__(self):
        self.base_url = "https://collectionapi.metmuseum.org/public/collection/v1"
        self.session = requests.Session()
        
    def get_all_object_ids(self):
        """获取所有藏品的ID列表"""
        print("正在获取所有藏品ID...")
        url = f"{self.base_url}/objects"
        response = self.session.get(url)
        
        if response.status_code == 200:
            data = response.json()
            total_ids = data['objectIDs']
            print(f"总共找到 {len(total_ids)} 件藏品")
            return total_ids
        else:
            print(f"获取ID失败: {response.status_code}")
            return []
    
    def get_object_details(self, object_id):
        """获取单个藏品的详细信息"""
        url = f"{self.base_url}/objects/{object_id}"
        try:
            response = self.session.get(url, timeout=10)
            if response.status_code == 200:
                return response.json()
            else:
                return None
        except Exception as e:
            print(f"获取藏品 {object_id} 失败: {e}")
            return None
    
    def scrape_all_artworks(self, limit=None, start_from=0, only_with_images=True):
        """
        爬取所有藏品
        limit: 限制数量（None = 全部）
        start_from: 从第几个开始（用于断点续传）
        only_with_images: 只爬有图片的作品
        """
        # 获取所有ID
        all_ids = self.get_all_object_ids()
        
        if not all_ids:
            return []
        
        # 从指定位置开始
        all_ids = all_ids[start_from:]
        
        artworks = []
        failed_ids = []
        checked_count = 0
        
        print(f"\n开始爬取藏品...")
        if only_with_images:
            print(f"只爬取有图片的作品，目标: {limit} 件")
        
        # 使用进度条
        pbar = tqdm(total=limit if limit else len(all_ids), desc="已获取")
        
        for obj_id in all_ids:
            # 如果已经达到目标数量，停止
            if limit and len(artworks) >= limit:
                break
                
            artwork = self.get_object_details(obj_id)
            checked_count += 1
            
            if artwork:
                # 如果只要有图片的，检查图片
                if only_with_images:
                    if artwork.get('primaryImage') or artwork.get('primaryImageSmall'):
                        artworks.append(artwork)
                        pbar.update(1)
                else:
                    artworks.append(artwork)
                    pbar.update(1)
            else:
                failed_ids.append(obj_id)
            
            # 每100条保存一次（防止程序中断丢失数据）
            if len(artworks) % 100 == 0 and len(artworks) > 0:
                self.save_checkpoint(artworks, start_from + checked_count)
            
            # 控制请求频率，避免被封IP
            time.sleep(0.1)
        
        pbar.close()
        
        print(f"\n成功获取: {len(artworks)} 件（共检查了 {checked_count} 件）")
        print(f"失败: {len(failed_ids)} 件")
        
        if failed_ids:
            with open('failed_ids.json', 'w') as f:
                json.dump(failed_ids, f)
            print("失败的ID已保存到 failed_ids.json")
        
        return artworks
    
    def save_checkpoint(self, artworks, last_index):
        """保存检查点"""
        filename = f"checkpoint_{last_index}.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(artworks, f, ensure_ascii=False, indent=2)
        print(f"\n已保存检查点: {filename}")
    
    def save_final_data(self, artworks, filename='met_artworks_full.json'):
        """保存最终数据"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(artworks, f, ensure_ascii=False, indent=2)
        print(f"\n所有数据已保存到: {filename}")
        print(f"文件大小: {os.path.getsize(filename) / 1024 / 1024:.2f} MB")
    
    def generate_statistics(self, artworks):
        """生成统计数据（和你原来的格式一样）"""
        stats = {
            'total_artworks': len(artworks),
            'categories': {
                'departments': {},
                'mediums': {},
                'cultures': {},
                'object_types': {},
                'centuries': {},
                'keywords': {}
            }
        }
        
        for art in artworks:
            # Departments
            dept = art.get('department', 'Unknown')
            stats['categories']['departments'][dept] = stats['categories']['departments'].get(dept, 0) + 1
            
            # Mediums
            medium = art.get('medium', 'Unknown')
            if medium:
                stats['categories']['mediums'][medium] = stats['categories']['mediums'].get(medium, 0) + 1
            
            # Cultures
            culture = art.get('culture') or 'Unknown'
            stats['categories']['cultures'][culture] = stats['categories']['cultures'].get(culture, 0) + 1
            
            # Object Types
            obj_type = art.get('objectName', 'Unknown')
            stats['categories']['object_types'][obj_type] = stats['categories']['object_types'].get(obj_type, 0) + 1
            
            # Keywords (from tags and title)
            if art.get('tags'):
                for tag in art['tags']:
                    term = tag.get('term', '')
                    if term:
                        stats['categories']['keywords'][term] = stats['categories']['keywords'].get(term, 0) + 1
        
        # 排序（按数量降序）
        for category in stats['categories']:
            stats['categories'][category] = dict(
                sorted(stats['categories'][category].items(), 
                       key=lambda x: x[1], reverse=True)
            )
        
        return stats


def main():
    scraper = METScraper()
    
    print("=" * 60)
    print("MET Museum 数据爬取工具")
    print("=" * 60)
    
    print("\n💡 建议：只爬取有图片的作品，数据质量更好！")
    
    choice = input("\n选择模式:\n1. 爬取10000件（推荐，约20分钟）\n2. 自定义数量\n3. 从断点继续\n请输入(1/2/3): ")
    
    if choice == '1':
        # 爬取10000件
        print("\n开始爬取10000件有图片的作品...")
        artworks = scraper.scrape_all_artworks(limit=10000, only_with_images=True)
        
    elif choice == '2':
        # 指定数量
        limit = int(input("请输入要爬取的数量: "))
        only_images = input("只要有图片的作品? (y/n, 默认y): ").lower() != 'n'
        artworks = scraper.scrape_all_artworks(limit=limit, only_with_images=only_images)
        
    elif choice == '3':
        # 断点续传
        start = int(input("从第几个ID开始: "))
        limit = int(input("还需要爬取多少件: "))
        only_images = input("只要有图片的作品? (y/n, 默认y): ").lower() != 'n'
        artworks = scraper.scrape_all_artworks(limit=limit, start_from=start, only_with_images=only_images)
    
    else:
        print("无效选择")
        return
    
    # 保存完整数据
    if artworks:
        scraper.save_final_data(artworks)
        
        # 生成统计数据
        print("\n正在生成统计数据...")
        stats = scraper.generate_statistics(artworks)
        
        with open('met_statistics.json', 'w', encoding='utf-8') as f:
            json.dump(stats, f, ensure_ascii=False, indent=2)
        
        print("统计数据已保存到: met_statistics.json")
        print("\n完成! 🎉")


if __name__ == "__main__":
    main()