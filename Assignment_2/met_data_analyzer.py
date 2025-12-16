import json
from collections import Counter
import re

def extract_century(date_str):
    """Extract century from date string"""
    if not date_str:
        return "Unknown"
    
    # Try to find year numbers
    years = re.findall(r'\d{4}', str(date_str))
    if years:
        year = int(years[0])
        century = (year - 1) // 100 + 1
        return f"{century}th Century"
    return "Unknown"

def extract_keywords(text, min_length=4):
    """Extract meaningful words from text"""
    if not text:
        return []
    
    # Convert to lowercase and split
    words = re.findall(r'\b[a-z]+\b', text.lower())
    
    # Filter out common stop words
    stop_words = {'the', 'and', 'for', 'with', 'from', 'this', 'that', 
                  'was', 'were', 'been', 'have', 'has', 'had', 'will',
                  'would', 'could', 'should', 'made', 'gift', 'fund'}
    
    return [w for w in words if len(w) >= min_length and w not in stop_words]

def analyze_met_data(json_file):
    """Analyze MET artwork data and generate statistics"""
    
    print("Loading data...")
    with open(json_file, 'r', encoding='utf-8') as f:
        artworks = json.load(f)
    
    print(f"Analyzing {len(artworks)} artworks...\n")
    
    # Initialize counters
    departments = Counter()
    mediums = Counter()
    cultures = Counter()
    object_types = Counter()
    centuries = Counter()
    all_keywords = []
    
    # Process each artwork
    for art in artworks:
        # Department
        dept = art.get('department', 'Unknown')
        if dept:
            departments[dept] += 1
        
        # Medium
        medium = art.get('medium', 'Unknown')
        if medium:
            mediums[medium] += 1
        
        # Culture
        culture = art.get('culture', 'Unknown')
        if culture:
            cultures[culture] += 1
        else:
            cultures['Unknown'] += 1
        
        # Object Type (from objectName)
        obj_type = art.get('objectName', 'Unknown')
        if obj_type:
            object_types[obj_type] += 1
        
        # Century (from objectDate)
        century = extract_century(art.get('objectDate'))
        centuries[century] += 1
        
        # Keywords (from title and tags)
        title = art.get('title', '')
        all_keywords.extend(extract_keywords(title))
        
        tags = art.get('tags', [])
        if tags:
            for tag in tags:
                if isinstance(tag, dict) and 'term' in tag:
                    all_keywords.extend(extract_keywords(tag['term']))
    
    # Count keywords
    keyword_counts = Counter(all_keywords)
    
    # Prepare output data
    output = {
        'total_artworks': len(artworks),
        'categories': {
            'departments': dict(departments.most_common()),
            'mediums': dict(mediums.most_common(20)),  # Top 20
            'cultures': dict(cultures.most_common()),
            'object_types': dict(object_types.most_common(20)),  # Top 20
            'centuries': dict(centuries.most_common()),
            'keywords': dict(keyword_counts.most_common(50))  # Top 50
        }
    }
    
    # Print statistics
    print("=" * 60)
    print("DATA ANALYSIS SUMMARY")
    print("=" * 60)
    
    print(f"\n1. DEPARTMENTS (Total: {len(departments)})")
    for dept, count in departments.most_common(10):
        print(f"   {dept}: {count}")
    
    print(f"\n2. MEDIUMS (Top 15 of {len(mediums)})")
    for medium, count in mediums.most_common(15):
        print(f"   {medium}: {count}")
    
    print(f"\n3. CULTURES (Total: {len(cultures)})")
    for culture, count in cultures.most_common(10):
        print(f"   {culture}: {count}")
    
    print(f"\n4. OBJECT TYPES (Top 15 of {len(object_types)})")
    for obj_type, count in object_types.most_common(15):
        print(f"   {obj_type}: {count}")
    
    print(f"\n5. CENTURIES (Total: {len(centuries)})")
    for century, count in sorted(centuries.items()):
        print(f"   {century}: {count}")
    
    print(f"\n6. KEYWORDS (Top 20 of {len(keyword_counts)})")
    for keyword, count in keyword_counts.most_common(20):
        print(f"   {keyword}: {count}")
    
    # Save to JSON
    output_file = 'met_statistics.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    
    print(f"\n{'=' * 60}")
    print(f"Statistics saved to: {output_file}")
    print(f"{'=' * 60}")
    
    return output

if __name__ == "__main__":
    analyze_met_data("met_artworks_full.json")