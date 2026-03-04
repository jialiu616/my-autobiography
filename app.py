from flask import Flask, render_template, request, jsonify
import json
import re
import random
from typing import Dict, List

app = Flask(__name__)

def count_chinese_characters(text: str) -> int:
    """精确计算中文汉字数量"""
    chinese_chars = re.findall(r'[\u4e00-\u9fff]', text)
    return len(chinese_chars)

def beautify_person_input(person_data: Dict) -> str:
    """美化和扩展人物描述，避免直接复制用户输入"""
    name = person_data.get('name', '').strip()
    relationship = person_data.get('relationship', '').strip()
    influence = person_data.get('influence', '').strip()
    
    if not name and not relationship and not influence:
        return ""
    
    # 扩展人物关系描述
    relationship_expansions = {
        "父亲": ["慈祥的父亲", "严厉而关爱的父亲", "默默付出的父亲"],
        "母亲": ["温柔的母亲", "勤劳善良的母亲", "无私奉献的母亲"],
        "老师": ["启蒙老师", "人生导师", "良师益友"],
        "朋友": ["知心好友", "挚友", "同窗好友"],
        "同学": ["同窗好友", "校园伙伴", "青春玩伴"],
        "同事": ["工作伙伴", "职场战友", "团队成员"]
    }
    
    expanded_relationship = relationship
    if relationship in relationship_expansions:
        expanded_relationship = random.choice(relationship_expansions[relationship])
    
    # 扩展影响力描述
    influence_templates = [
        "他/她的{quality}品格深深感染了我，让我明白了{lesson}",
        "通过与他/她的相处，我学会了{skill}，这对我后来的{area}发展产生了重要影响",
        "他/她用{method}的方式启发了我，使我懂得了{understanding}",
        "那段经历让我深刻体会到{insight}，成为我人生路上的重要财富"
    ]
    
    if influence:
        # 避免直接复制，进行语义转换
        expanded_influence = random.choice(influence_templates).format(
            quality=random.choice(["坚韧不拔", "乐观向上", "诚实守信", "勤奋好学"]),
            lesson=random.choice(["坚持的意义", "努力的价值", "诚信的重要性"]),
            skill=random.choice(["独立思考", "团队合作", "沟通表达"]),
            area=random.choice(["学业", "事业", "人际关系"]),
            method=random.choice(["言传身教", "潜移默化", "循循善诱"]),
            understanding=random.choice(["责任担当", "感恩之心", "终身学习"]),
            insight=random.choice(["成长的真谛", "成功的内涵", "幸福的本质"])
        )
    else:
        expanded_influence = random.choice([
            "这段师生情谊成为我前进路上的明灯",
            "这份友谊伴随我走过人生的重要阶段",
            "这种亲情给了我无穷的力量和温暖"
        ])
    
    # 构建完整的扩展描述
    if name and relationship:
        return f"{name}，作为我的{expanded_relationship}，{expanded_influence}"
    elif name:
        return f"{name}在我的人生中扮演了重要角色，{expanded_influence}"
    elif relationship:
        return f"我的{expanded_relationship}{expanded_influence}"
    else:
        return expanded_influence

def beautify_memory_input(memory_data: Dict) -> str:
    """美化和扩展回忆描述，避免直接复制用户输入"""
    title = memory_data.get('title', '').strip()
    description = memory_data.get('description', '').strip()
    impact = memory_data.get('impact', '').strip()
    
    if not title and not description and not impact:
        return ""
    
    # 扩展标题描述
    title_expansions = {
        "第一次获奖": ["初次品尝成功的喜悦", "收获第一份荣誉的难忘时刻"],
        "高考经历": ["人生的重要转折点", "青春岁月的关键考验"],
        "初恋": ["青春年华的美好回忆", "懵懂情感的珍贵体验"],
        "毕业": ["学生时代的完美句号", "新的人生篇章的开始"],
        "工作面试": ["踏入职场的第一步", "职业生涯的重要起点"]
    }
    
    expanded_title = title
    if title in title_expansions:
        expanded_title = random.choice(title_expansions[title])
    
    # 创建丰富的描述模板（去除markdown格式）
    description_templates = [
        "那是{time}的一天，{setting}。{detail}整个过程让我{feeling}，至今难以忘怀。",
        "回想起{event}的经历，{circumstance}。{process}最终{outcome}，给我留下了深刻的印记。",
        "{situation}下，我经历了{experience}。{challenge}让我{growth}，这份收获弥足珍贵。"
    ]
    
    # 扩展描述内容
    if description:
        # 提取关键信息并重新组织
        expanded_description = random.choice(description_templates).format(
            time=random.choice(["阳光明媚", "细雨绵绵", "秋高气爽", "寒冬腊月"]),
            setting=random.choice(["校园里", "办公室中", "家中客厅", "街头巷尾"]),
            detail=random.choice([
                "紧张而兴奋的心情溢于言表",
                "忐忑不安的情绪挥之不去", 
                "满怀期待的眼神闪闪发光",
                "激动得彻夜难眠"
            ]),
            feeling=random.choice(["热血沸腾", "感慨万千", "欣喜若狂", "五味杂陈"]),
            event=expanded_title,
            circumstance=random.choice([
                "面对前所未有的挑战",
                "站在人生的重要十字路口",
                "迎接命运的考验"
            ]),
            process=random.choice([
                "经过不懈的努力和坚持",
                "凭借智慧和勇气克服困难",
                "在挫折中不断成长进步"
            ]),
            outcome=random.choice([
                "取得了令人满意的结果",
                "收获了宝贵的人生经验",
                "实现了心中的目标理想"
            ]),
            situation=random.choice([
                "在关键时刻",
                "面临重大选择时",
                "遭遇困境挑战之际"
            ]),
            experience=random.choice([
                "刻骨铭心的成长历程",
                "意义非凡的人生体验",
                "值得铭记的重要时刻"
            ]),
            challenge=random.choice([
                "重重困难的阻挠",
                "各种挫折的考验",
                "意想不到的阻碍"
            ]),
            growth=random.choice([
                "变得更加坚强勇敢",
                "获得了宝贵的经验教训",
                "明白了人生的真谛"
            ])
        )
    else:
        expanded_description = random.choice([
            f"关于{expanded_title}的记忆，虽然时间已经过去很久，但那份感动依然清晰如昨。",
            f"每当回想起{expanded_title}的点点滴滴，心中总是充满温暖和感激。"
        ])
    
    # 扩展影响描述
    impact_templates = [
        "这次经历让我深刻领悟到{insight}，{benefit}对我今后的发展产生了深远影响。",
        "通过{experience}，我学会了{lesson}，{application}让我受益匪浅。",
        "{realization}让我明白了{truth}，{consequence}改变了我对{aspect}的看法。"
    ]
    
    if impact:
        expanded_impact = random.choice(impact_templates).format(
            insight=random.choice(["坚持的力量", "努力的意义", "成长的价值"]),
            benefit=random.choice(["这种品质", "这些经验", "这份感悟"]),
            experience=expanded_title.lower(),
            lesson=random.choice(["永不放弃", "保持初心", "勇于尝试"]),
            application=random.choice(["在工作中", "在生活中", "在学习中"]),
            realization=random.choice(["这段经历", "那次挫折", "那个选择"]),
            truth=random.choice(["成功需要付出", "困难是成长的阶梯", "坚持就是胜利"]),
            consequence=random.choice(["从此以后", "自那以后", "从那时起"]),
            aspect=random.choice(["人生", "工作", "学习", "生活"])
        )
    else:
        expanded_impact = random.choice([
            "这份经历成为我人生路上的宝贵财富。",
            "这次体验让我对未来充满信心和期待。",
            "这段回忆至今仍激励着我不断前行。"
        ])
    
    # 返回纯文本格式，去除markdown
    return f"{expanded_title}\n\n{expanded_description}{expanded_impact}"

def generate_enhanced_people_content(people_list: List[Dict], allocated_words: int) -> str:
    """生成增强的人物描述内容"""
    if not people_list:
        return "在我的成长路上，遇到了许多善良的人们，他们的关怀和支持如春风化雨般滋润着我的心田。"
    
    content_parts = []
    for person in people_list[:2]:  # 只处理前两个人物，避免过长
        enhanced_description = beautify_person_input(person)
        if enhanced_description:
            content_parts.append(enhanced_description)
    
    if not content_parts:
        return "在我的人生旅途中，有许多重要的人给予我帮助和指导，他们是我成长路上的引路人。"
    
    combined_content = "；".join(content_parts) + "。"
    
    # 确保字数符合要求
    current_count = count_chinese_characters(combined_content)
    if current_count < allocated_words:
        # 添加补充内容
        supplement = random.choice([
            "这些珍贵的人际关系如灯塔般指引着我前进的方向。",
            "每一份真挚的情感都成为我生命中最宝贵的财富。",
            "这些美好的相遇让我的人生更加丰富多彩。"
        ])
        combined_content += supplement
    
    return combined_content[:allocated_words] if count_chinese_characters(combined_content) > allocated_words else combined_content

def generate_enhanced_memories_content(memories_list: List[Dict], allocated_words: int) -> str:
    """生成增强的回忆内容"""
    if not memories_list:
        return "人生路上有许多难忘的片段，每一次经历都是成长的足迹，每一滴汗水都闪耀着奋斗的光芒。"
    
    content_parts = []
    for memory in memories_list[:2]:  # 只处理前两个回忆，避免过长
        enhanced_description = beautify_memory_input(memory)
        if enhanced_description:
            content_parts.append(enhanced_description)
    
    if not content_parts:
        return "回顾过往岁月，那些珍贵的回忆如珍珠般串联起我人生的项链，每一颗都闪闪发光。"
    
    combined_content = "\n\n".join(content_parts)
    
    # 确保字数符合要求
    current_count = count_chinese_characters(combined_content)
    if current_count < allocated_words:
        # 添加补充内容
        supplement = random.choice([
            "\n\n这些珍贵的经历不仅丰富了我的人生阅历，更塑造了我坚韧不拔的性格。",
            "\n\n每一段回忆都是生命的馈赠，让我在人生的道路上走得更加坚定从容。",
            "\n\n时光荏苒，但这些美好的记忆将永远珍藏在心底，成为前行的动力源泉。"
        ])
        combined_content += supplement
    
    # 如果字数超限，适当截断
    if count_chinese_characters(combined_content) > allocated_words:
        chinese_chars = re.findall(r'[\u4e00-\u9fff]', combined_content)
        combined_content = ''.join(chinese_chars[:allocated_words])
    
    return combined_content

def get_precise_word_allocation(target_count: int) -> Dict:
    """精确的字数分配策略"""
    # 更保守的分配比例，确保能达到目标字数
    if target_count <= 800:
        return {
            "opening": 100,
            "childhood": 150,
            "people": 200,
            "memories": 200,
            "reflection": 100,
            "conclusion": 50
        }
    elif target_count <= 1200:
        return {
            "opening": 150,
            "childhood": 250,
            "people": 300,
            "memories": 300,
            "reflection": 150,
            "conclusion": 50
        }
    elif target_count <= 1800:
        return {
            "opening": 200,
            "childhood": 350,
            "people": 450,
            "memories": 450,
            "reflection": 250,
            "conclusion": 100
        }
    else:  # 2500字
        return {
            "opening": 300,
            "childhood": 500,
            "people": 600,
            "memories": 600,
            "reflection": 400,
            "conclusion": 100
        }

def generate_expanded_section_content(section_type: str, allocated_words: int, data: Dict) -> str:
    """生成扩展的内容段落以满足字数要求"""
    # 为每个部分准备更丰富的内容模板
    expanded_templates = {
        "opening": [
            "{hook}，那是在{place}的{period}。{additional_detail}",
            "回望人生路，最难忘怀的是{date}那个特殊的日子，在{place}迎来生命的曙光。{additional_detail}",
            "时光荏苒，但{date}的记忆依然鲜活，那是{period}的一个美好开端。{additional_detail}"
        ],
        "childhood": [
            "童年的记忆里，充满了{place}特有的温暖与美好。{period}给了我们独特的成长环境。{more_details}",
            "小时候的日子总是那么纯真快乐，在{place}的怀抱中度过了无忧无虑的童年时光。{more_details}",
            "那些年在{place}的成长经历，如今想来依然温暖如春，{period}见证了我们的蜕变。{more_details}"
        ],
        "people": [
            "{name}，{relationship}，{influence}。{elaboration}那份温暖至今还深深影响着我。",
            "{name}在我{relationship}中发挥了重要作用，{influence}。{elaboration}正是这份指引让我走向了今天的自己。"
        ],
        "memories": [
            "**{title}**\n\n{description}。{impact}。{insight}那一刻我才明白，原来成长就是这样痛并快乐着的过程。",
            "**{title}**\n\n{description}。{impact}。{insight}现在回想起来，那份经历教会了我什么是真正的坚持。"
        ],
        "reflection": [
            "回望来路，{period}塑造了最初的我，而一路走来的点点滴滴，则成就了今天的自己。{philosophy}",
            "从{place}出发，经过成长与蜕变的洗礼，终于找到了属于自己的人生答案。{philosophy}",
            "时光是最好的见证者，它记录着从青涩到成熟的每一个足迹，也见证着精彩人生。{philosophy}"
        ],
        "conclusion": [
            "最好的人生，不是没有遗憾，而是学会与遗憾和解，在不完美中寻找完美。{wisdom}",
            "每个人都是自己人生的作者，重要的不是起点在哪里，而是要用心书写每一个章节。{wisdom}",
            "时光不会倒流，但记忆可以永恒，那些珍贵的经历将永远照亮前行的路。{wisdom}"
        ]
    }
    
    templates = expanded_templates.get(section_type, ["默认内容"])
    template = random.choice(templates)
    
    # 填充模板变量
    additional_details = {
        "opening": "那个年代充满了机遇与挑战，每个人都在寻找属于自己的道路。",
        "childhood": "记得那些夏日午后的蝉鸣，冬日清晨的薄雾，都成为了珍贵的回忆。",
        "people": "在他的悉心指导下，我逐渐找到了学习的乐趣和方法。",
        "memories": "那份荣誉不仅是对我能力的认可，更是对我努力的回报。",
        "reflection": "每一步都算数，每一个选择都在塑造着未来的模样。",
        "conclusion": "人生没有标准答案，每个人都在书写属于自己的传奇。"
    }
    
    if section_type == "opening":
        template = template.format(
            hook=random.choice([
                "命运的齿轮在那个特殊的时刻开始转动",
                "时光倒流到那个改变一切的日子",
                "如果要讲述我的故事，得从那个决定性的瞬间说起"
            ]),
            place=data.get('beautified_place', ''),
            period=data.get('period_desc', ''),
            date=data.get('birth_date', ''),
            additional_detail=additional_details.get(section_type, "")
        )
    elif section_type == "childhood":
        template = template.format(
            place=data.get('beautified_place', ''),
            period=data.get('period_desc', ''),
            more_details=additional_details.get(section_type, "")
        )
    elif section_type == "people" and data.get('people'):
        person = data['people'][0] if data['people'] else {}
        template = template.format(
            name=person.get('name', '重要的人'),
            relationship=person.get('relationship', '生命中'),
            influence=person.get('influence', '产生了深远影响'),
            elaboration=additional_details.get(section_type, "")
        )
    elif section_type == "memories" and data.get('memories'):
        memory = data['memories'][0] if data['memories'] else {}
        template = template.format(
            title=memory.get('title', '重要经历'),
            description=memory.get('description', '珍贵回忆'),
            impact=memory.get('impact', '深刻影响'),
            insight=additional_details.get(section_type, "")
        )
    elif section_type == "reflection":
        template = template.format(
            period=data.get('period_desc', ''),
            place=data.get('beautified_place', ''),
            philosophy=additional_details.get(section_type, "")
        )
    elif section_type == "conclusion":
        template = template.format(
            wisdom=additional_details.get(section_type, "")
        )
    
    # 确保字数符合要求
    current_count = count_chinese_characters(template)
    
    # 如果字数不够，添加填充内容
    if current_count < allocated_words:
        needed_chars = allocated_words - current_count
        filler_content = "岁月如歌，人生如梦。每一个选择都在书写着独特的故事。经历过的风雨，终将成为明天的彩虹。时光荏苒，但那些珍贵的记忆永远不会褪色。"
        chinese_chars = re.findall(r'[\u4e00-\u9fff]', filler_content)
        
        if needed_chars > 0 and len(chinese_chars) > 0:
            additional_text = ''.join(chinese_chars[:min(needed_chars, len(chinese_chars))])
            template += additional_text
    
    # 如果字数过多，截断
    elif current_count > allocated_words:
        chinese_chars = re.findall(r'[\u4e00-\u9fff]', template)
        if len(chinese_chars) > allocated_words:
            template = ''.join(chinese_chars[:allocated_words])
    
    return template
    """根据目标字数分配各部分内容字数"""
    if target_count <= 800:
        return {
            "opening": 80,
            "childhood": 120,
            "people": 150,
            "memories": 150,
            "reflection": 200,
            "conclusion": 100
        }
    elif target_count <= 1200:
        return {
            "opening": 120,
            "childhood": 200,
            "people": 250,
            "memories": 250,
            "reflection": 280,
            "conclusion": 100
        }
    elif target_count <= 1800:
        return {
            "opening": 150,
            "childhood": 300,
            "people": 400,
            "memories": 400,
            "reflection": 400,
            "conclusion": 150
        }
    else:  # 2500字
        return {
            "opening": 200,
            "childhood": 400,
            "people": 500,
            "memories": 500,
            "reflection": 600,
            "conclusion": 300
        }

def beautify_birthplace(place: str) -> str:
    """美化出生地描述"""
    beautified = {
        "北京": "古都北京，这座承载着千年文明的皇城根下",
        "上海": "魔都上海，这座融合传统与现代的国际大都市中",
        "深圳": "鹏城深圳，这座充满创新活力的改革开放前沿",
        "广州": "羊城广州，这座历史悠久的商贸名城之中",
        "成都": "蓉城成都，这座悠闲宜居的天府之国里",
        "杭州": "人间天堂杭州，这座诗意盎然的江南水乡中",
        "西安": "古都西安，这座十三朝古都的历史底蕴里",
        "武汉": "江城武汉，这座九省通衢的战略要地中"
    }
    return beautified.get(place, f"美丽的{place}")

def beautify_time_period(year: int) -> str:
    """美化时代背景描述"""
    periods = {
        1980: "改革开放的春风刚刚吹起的年代",
        1985: "经济特区建设如火如荼的黄金时期",
        1990: "市场经济浪潮席卷全国的关键节点",
        1995: "互联网萌芽与传统经济并存的转型期",
        2000: "新世纪钟声敲响前的蓄势待发时刻",
        2005: "全球化浪潮汹涌澎湃的发展阶段",
        2010: "移动互联网革命悄然兴起的新纪元",
        2015: "创新创业热潮风起云涌的时代"
    }
    
    for threshold, description in sorted(periods.items()):
        if year >= threshold:
            return description
    return "充满机遇与挑战的美好时代"

def generate_section_content(section_type: str, allocated_words: int, data: Dict) -> str:
    """生成指定字数的内容段落"""
    content_templates = {
        "opening": [
            "{hook}，那是在{place}的{period}。",
            "回望人生路，最难忘怀的是{date}那个特殊的日子，在{place}迎来生命的曙光。",
            "时光荏苒，但{date}的记忆依然鲜活，那是{period}的一个美好开端。"
        ],
        "childhood": [
            "童年的记忆里，充满了{place}特有的温暖与美好。{period}给了我们独特的成长环境。",
            "小时候的日子总是那么纯真快乐，在{place}的怀抱中度过了无忧无虑的童年时光。",
            "那些年在{place}的成长经历，如今想来依然温暖如春，{period}见证了我们的蜕变。"
        ],
        "people": [
            "{name}，{relationship}，{influence}。那份温暖至今还深深影响着我。",
            "{name}在我{relationship}中发挥了重要作用，{influence}，正是这份指引让我走向了今天的自己。"
        ],
        "memories": [
            "**{title}**\n\n{description}。{impact}。那一刻我才明白，原来成长就是这样痛并快乐着的过程。",
            "**{title}**\n\n{description}。{impact}。现在回想起来，那份经历教会了我什么是真正的坚持。"
        ],
        "reflection": [
            "回望来路，{period}塑造了最初的我，而一路走来的点点滴滴，则成就了今天的自己。",
            "从{place}出发，经过成长与蜕变的洗礼，终于找到了属于自己的人生答案。",
            "时光是最好的见证者，它记录着从青涩到成熟的每一个足迹，也见证着精彩人生。"
        ],
        "conclusion": [
            "最好的人生，不是没有遗憾，而是学会与遗憾和解，在不完美中寻找完美。",
            "每个人都是自己人生的作者，重要的不是起点在哪里，而是要用心书写每一个章节。",
            "时光不会倒流，但记忆可以永恒，那些珍贵的经历将永远照亮前行的路。"
        ]
    }
    
    templates = content_templates.get(section_type, ["默认内容"])
    template = random.choice(templates)
    
    # 填充模板变量
    if section_type == "opening":
        template = template.format(
            hook=random.choice([
                "命运的齿轮在那个特殊的时刻开始转动",
                "时光倒流到那个改变一切的日子",
                "如果要讲述我的故事，得从那个决定性的瞬间说起"
            ]),
            place=data.get('beautified_place', ''),
            period=data.get('period_desc', ''),
            date=data.get('birth_date', '')
        )
    elif section_type == "childhood":
        template = template.format(
            place=data.get('beautified_place', ''),
            period=data.get('period_desc', '')
        )
    elif section_type == "people" and data.get('people'):
        person = data['people'][0] if data['people'] else {}
        template = template.format(
            name=person.get('name', '重要的人'),
            relationship=person.get('relationship', '生命中'),
            influence=person.get('influence', '产生了深远影响')
        )
    elif section_type == "memories" and data.get('memories'):
        memory = data['memories'][0] if data['memories'] else {}
        template = template.format(
            title=memory.get('title', '重要经历'),
            description=memory.get('description', '珍贵回忆'),
            impact=memory.get('impact', '深刻影响')
        )
    elif section_type == "reflection":
        template = template.format(
            period=data.get('period_desc', ''),
            place=data.get('beautified_place', '')
        )
    
    # 确保字数符合要求（简单截断法）
    current_count = count_chinese_characters(template)
    if current_count > allocated_words:
        # 简单截断到目标字数
        chinese_chars = re.findall(r'[\u4e00-\u9fff]', template)
        if len(chinese_chars) > allocated_words:
            template = ''.join(chinese_chars[:allocated_words])
    
    return template

def generate_precise_autobiography(user_data: Dict) -> str:
    """生成精确字数控制的自传"""
    target_word_count = int(user_data.get('word_count', 1200))
    allocation = get_precise_word_allocation(target_word_count)
    
    # 处理用户输入
    birth_date = user_data.get('birth_date', '某年某月某日')
    birth_year = int(birth_date.split('-')[0]) if '-' in birth_date else 1990
    birthplace = user_data.get('birthplace', '某城市')
    
    processed_data = {
        'birth_date': birth_date,
        'beautified_place': beautify_birthplace(birthplace),
        'period_desc': beautify_time_period(birth_year),
        'people': user_data.get('influential_people', []),
        'memories': user_data.get('memories', [])
    }
    
    # 生成各部分内容
    content_parts = []
    
    # 开场白
    opening = generate_expanded_section_content("opening", allocation["opening"], processed_data)
    content_parts.append(opening)
    content_parts.append("")
    
    # 童年回忆
    childhood = generate_expanded_section_content("childhood", allocation["childhood"], processed_data)
    content_parts.append(childhood)
    content_parts.append("")
    
    # 重要人物
    if processed_data['people']:
        content_parts.append("生命中的重要他人")
        content_parts.append("")
        people_content = generate_enhanced_people_content(processed_data['people'], allocation["people"])
        content_parts.append(people_content)
        content_parts.append("")
    
    # 重要回忆
    if processed_data['memories']:
        content_parts.append("刻骨铭心的经历")
        content_parts.append("")
        memories_content = generate_enhanced_memories_content(processed_data['memories'], allocation["memories"])
        content_parts.append(memories_content)
        content_parts.append("")
    
    # 人生感悟
    content_parts.append("人生感悟")
    content_parts.append("")
    reflection = generate_expanded_section_content("reflection", allocation["reflection"], processed_data)
    content_parts.append(reflection)
    content_parts.append("")
    
    # 结尾
    conclusion = generate_expanded_section_content("conclusion", allocation["conclusion"], processed_data)
    content_parts.append(conclusion)
    content_parts.append("")
    content_parts.append("*——完——*")
    
    # 统计实际字数
    final_content = "\n".join(content_parts)
    actual_count = count_chinese_characters(final_content)
    
    # 添加字数标注
    content_parts.append("")
    content_parts.append(f"*本文共{actual_count}字，目标字数{target_word_count}字*")
    
    return "\n".join(content_parts)
    """生成精确字数控制的自传"""
    target_word_count = int(user_data.get('word_count', 1200))
    allocation = get_word_count_allocation(target_word_count)
    
    # 处理用户输入
    birth_date = user_data.get('birth_date', '某年某月某日')
    birth_year = int(birth_date.split('-')[0]) if '-' in birth_date else 1990
    birthplace = user_data.get('birthplace', '某城市')
    
    processed_data = {
        'birth_date': birth_date,
        'beautified_place': beautify_birthplace(birthplace),
        'period_desc': beautify_time_period(birth_year),
        'people': user_data.get('influential_people', []),
        'memories': user_data.get('memories', [])
    }
    
    # 生成各部分内容
    content_parts = []
    
    # 开场白
    opening = generate_section_content("opening", allocation["opening"], processed_data)
    content_parts.append(opening)
    content_parts.append("")
    
    # 童年回忆
    childhood = generate_section_content("childhood", allocation["childhood"], processed_data)
    content_parts.append(childhood)
    content_parts.append("")
    
    # 重要人物
    if processed_data['people']:
        content_parts.append("## 生命中的重要他人")
        content_parts.append("")
        people_content = generate_section_content("people", allocation["people"], processed_data)
        content_parts.append(people_content)
        content_parts.append("")
    
    # 重要回忆
    if processed_data['memories']:
        content_parts.append("## 刻骨铭心的经历")
        content_parts.append("")
        memories_content = generate_section_content("memories", allocation["memories"], processed_data)
        content_parts.append(memories_content)
        content_parts.append("")
    
    # 人生感悟
    content_parts.append("## 人生感悟")
    content_parts.append("")
    reflection = generate_section_content("reflection", allocation["reflection"], processed_data)
    content_parts.append(reflection)
    content_parts.append("")
    
    # 结尾
    conclusion = generate_section_content("conclusion", allocation["conclusion"], processed_data)
    content_parts.append(conclusion)
    content_parts.append("")
    content_parts.append("*——完——*")
    
    # 统计实际字数
    final_content = "\n".join(content_parts)
    actual_count = count_chinese_characters(final_content)
    
    # 添加字数标注
    content_parts.append("")
    content_parts.append(f"*本文共{actual_count}字，目标字数{target_word_count}字*")
    
    return "\n".join(content_parts)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    try:
        data = request.get_json()
        if not data:
            raise ValueError("No data received")
        
        autobiography = generate_precise_autobiography(data)
        actual_word_count = count_chinese_characters(autobiography)
        target_word_count = int(data.get('word_count', 1200))
        
        return jsonify({
            'success': True,
            'autobiography': autobiography,
            'target_word_count': target_word_count,
            'actual_word_count': actual_word_count
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)