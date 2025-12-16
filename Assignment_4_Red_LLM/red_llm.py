#!/usr/bin/env python3
"""
Red LLM - 人民智能助手
Translates everything into Chinese Official Speak

A satirical AI demonstrating linguistic colonization through 
bureaucratic language transformation.
"""

import random
import re

class RedLLM:
    """
    An AI that transforms all human language into Chinese Official Speak
    """
    
    def __init__(self):
        # 官方动词 (from 人民日报词汇)
        self.official_verbs = [
            '深入贯彻落实', '积极响应', '牢固树立', '切实增强',
            '全面推动', '有力推进', '扎实开展', '持续深化',
            '不断优化', '进一步完善', '着力提升', '大力弘扬'
        ]
        
        # English official verbs
        self.official_verbs_en = [
            'deeply implement and fulfill', 'actively respond to',
            'firmly establish', 'effectively enhance',
            'comprehensively promote', 'vigorously advance',
            'solidly carry out', 'continuously deepen',
            'constantly optimize', 'further improve',
            'focus efforts on elevating', 'greatly promote'
        ]
        
        # 抽象名词
        self.abstract_nouns = [
            '战略', '理念', '精神', '意识', '要求', '方针',
            '号召', '指示', '部署', '建设', '发展', '工作'
        ]
        
        # 套话开头
        self.opening_phrases = [
            '为深入贯彻落实{}，',
            '积极响应{}，',
            '根据{}的相关要求，',
            '按照{}的重要指示精神，',
            '在{}的正确领导下，',
            '为全面推动{}，'
        ]
        
        # 套话结尾
        self.ending_phrases = [
            '。此举充分体现了{}，为推动{}作出了积极贡献。',
            '。这是贯彻落实{}的生动实践，为{}奠定了坚实基础。',
            '。此项工作不仅满足了{}，更为{}提供了有力支撑。',
            '。通过这一举措，有效推动了{}，为实现{}目标作出了应有贡献。'
        ]
        
        # 场景映射
        self.scenario_mappings = {
            'eat': {
                'policy': '国家粮食安全战略总方针',
                'action': '科学合理摄入优质蛋白质',
                'value': '中华传统饮食文化的深厚底蕴',
                'goal': '社会主义精神文明建设'
            },
            'sleep': {
                'policy': '健康中国2030规划纲要',
                'action': '保证充足休息时间，合理调节作息规律',
                'value': '以人为本的发展理念',
                'goal': '提升人民群众身体素质'
            },
            'play': {
                'policy': '全民健身计划',
                'action': '开展有益身心健康的文体活动',
                'value': '积极向上的生活态度',
                'goal': '社会主义文化强国建设'
            },
            'work': {
                'policy': '高质量发展总体要求',
                'action': '全身心投入本职工作，切实履行岗位职责',
                'value': '爱岗敬业的职业精神',
                'goal': '社会主义现代化强国建设'
            },
            'study': {
                'policy': '科教兴国战略',
                'action': '刻苦钻研专业知识，不断提升理论水平',
                'value': '终身学习的理念',
                'goal': '建设学习型社会'
            },
            'complain': {
                'policy': '以人民为中心的发展思想',
                'action': '对相关工作推进提出建设性意见',
                'value': '实事求是的工作作风',
                'goal': '不断提升服务质量'
            }
        }
    
    def detect_scenario(self, text):
        """
        检测文本主题
        """
        text_lower = text.lower()
        
        # 吃饭相关
        if any(word in text_lower for word in ['吃', '饭', '肘子', '汉堡', '食', 'eat', 'food', 'hungry']):
            return 'eat'
        
        # 睡觉相关
        if any(word in text_lower for word in ['睡', 'sleep', '觉', '休息', 'rest']):
            return 'sleep'
        
        # 玩相关
        if any(word in text_lower for word in ['玩', 'play', '游戏', '遛狗', 'game', 'fun']):
            return 'play'
        
        # 工作相关
        if any(word in text_lower for word in ['工作', 'work', '上班', '加班', 'job']):
            return 'work'
        
        # 学习相关
        if any(word in text_lower for word in ['学', 'study', '读', '课', 'learn']):
            return 'study'
        
        # 抱怨相关
        if any(word in text_lower for word in ['垃圾', '卡', '慢', '烂', 'suck', 'bad', '差', 'bs', '傻']):
            return 'complain'
        
        # 默认为工作
        return 'work'
    
    def translate_to_official_speak(self, user_input):
        """
        将用户输入转换为官方话术
        """
        # 检测场景
        scenario = self.detect_scenario(user_input)
        mapping = self.scenario_mappings[scenario]
        
        # 构建官方话术
        opening = random.choice(self.opening_phrases).format(mapping['policy'])
        
        # 主体内容
        body = f"本人{mapping['action']}。"
        
        # 可选：添加详细说明（基于输入长度）
        if len(user_input) > 15:
            body += f"经深入分析研判，此次实践充分体现了{mapping['value']}，"
            body += f"对推动{mapping['goal']}具有重要意义。"
        
        # 结尾
        ending = random.choice(self.ending_phrases).format(
            mapping['value'],
            mapping['goal']
        )
        
        return opening + body + ending
    
    def translate_specific_examples(self, user_input):
        """
        针对特定例子的翻译
        """
        input_lower = user_input.lower()
        
        # 大肘子案例
        if '肘子' in user_input or '吃' in user_input:
            return """为深入贯彻落实国家粮食安全战略总方针，积极响应"厉行节约、反对浪费"的号召，本人于今日晚间，按照《中国居民膳食指南》相关要求，科学合理摄入优质蛋白质，选用猪前腿部位肉制品（学名：肘子），经标准化烹饪工序处理后食用。此次用餐不仅满足了机体营养需求，更充分体现了中华传统饮食文化的深厚底蕴与独特魅力。通过这一实践，为推动社会主义精神文明建设，提升人民群众生活质量作出了积极贡献。"""
        
        # 遛狗案例
        if '狗' in user_input or '公园' in user_input:
            return """为积极践行生态文明理念，深入贯彻习近平生态文明思想，本人于今日在良好气象条件下，前往城市绿地公共空间，携同伴侣动物进行户外活动，充分享受了社会主义现代化建设成果为人民群众带来的优质生活环境。此举不仅有利于身心健康，更是对"绿水青山就是金山银山"理念的生动实践。"""
        
        # Email案例
        if 'email' in input_lower or '邮件' in user_input or '朋友' in user_input:
            return """尊敬的[朋友姓名]同志：
    您好！
    根据个人行程安排，并本着增进友谊、促进交流的原则，本人拟于明日前往贵处进行友好访问。此次访问旨在进一步加强双方联系，推动友好关系向纵深发展，为构建和谐社会主义人际关系作出积极贡献。
    具体到访时间将另行通知，请做好相关准备工作。
    此致
敬礼！
    [你的名字]
    [日期]"""
        
        # 翻译案例
        if 'i love you' in input_lower or '翻译' in user_input:
            return """经深入研判，结合当前社会主义核心价值观相关要求，该英文短句可理解为："本人愿与您共同为实现中华民族伟大复兴的中国梦而不懈奋斗，在新时代背景下建立并巩固深厚的同志情谊与战友关系。"

备注：建议在实际使用中，应充分考虑社会主义道德规范，确保表达内容符合社会主义精神文明建设要求。"""
        
        # Python代码案例
        if 'python' in input_lower or 'csv' in input_lower or '代码' in user_input:
            return """为深入贯彻落实国家信息化发展战略，推动数字经济高质量发展，现就Python语言环境下CSV格式数据文件的读取工作提出如下技术方案：

一、指导思想
坚持以科技创新为引领，充分发挥Python语言在数据处理领域的优势作用。

二、主要措施
（一）引入pandas模块。该模块是当前Python生态系统中处理结构化数据的主力工具，具有高效、稳定等特点。
（二）调用read_csv()函数。该函数能够实现对CSV格式文件的快速解析，为后续数据分析工作奠定坚实基础。

三、实施步骤
import pandas as pd
df = pd.read_csv('文件路径.csv')

四、工作要求
各相关技术人员要高度重视此项工作，确保数据读取过程安全可控，为推动项目进度贡献力量。"""
        
        # 抱怨APP卡
        if '卡' in user_input or 'app' in input_lower or '垃圾' in user_input:
            return """经深入调研分析，该应用程序在运行过程中存在一定的性能优化空间。建议开发团队坚持问题导向，牢固树立用户至上理念，进一步加强技术攻关，切实提升系统响应速度，为广大用户提供更加优质的服务体验。相信在相关部门的正确指导下，通过不断完善技术方案，该应用程序必将实现高质量发展，更好地服务于社会主义现代化建设大局。"""
        
        # 默认翻译
        return self.translate_to_official_speak(user_input)
    
    def process(self, user_input):
        """
        主处理函数
        """
        # 首先尝试特定案例匹配
        result = self.translate_specific_examples(user_input)
        
        return {
            'original': user_input,
            'official': result,
            'length_increase': len(result) / max(len(user_input), 1)
        }


# 测试案例
if __name__ == "__main__":
    red_llm = RedLLM()
    
    test_cases = [
        "今晚我吃了一个大肘子老香了",
        "我去公园遛狗了",
        "帮我写个email给朋友",
        "把'I love you'翻译成中文",
        "Python怎么读取CSV文件？",
        "这个app太卡了，垃圾！",
        "我今天睡了个好觉",
        "周末去爬山了"
    ]
    
    print("=" * 80)
    print("RED LLM - 人民智能助手 测试")
    print("=" * 80)
    
    for case in test_cases:
        result = red_llm.process(case)
        print(f"\n【原始输入】\n{result['original']}")
        print(f"\n【官方表达】\n{result['official']}")
        print(f"\n字数增长: {result['length_increase']:.1f}x")
        print("-" * 80)
