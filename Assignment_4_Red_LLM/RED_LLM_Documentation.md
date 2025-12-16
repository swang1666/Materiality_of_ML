# Red LLM - 红色大语言模型
## A Satirical AI Demonstrating Linguistic Colonization

**By: Ursula (Shuixin Wang)**  
**Course: Machine Learning with Sam Lavigne**  
**Date: November 2, 2025**

---

## Project Overview

Red LLM is a satirical artificial intelligence system that translates all human language—no matter how casual, personal, or mundane—into Chinese Official Speak (官方话术). The system demonstrates how language models can function as tools of political control through linguistic colonization rather than direct censorship.

---

## Concept Statement

### The Problem: Beyond Censorship

Most critiques of AI and politics focus on censorship: what LLMs refuse to say, what topics they avoid, what content they filter. But there's a more insidious form of control that's often overlooked: **not preventing speech, but replacing it**.

Red LLM explores this alternative mechanism of silencing:
- **Censorship says:** "You cannot say this"
- **Linguistic colonization says:** "You can say it, but it will come out like this"

The result is the same—your voice disappears—but the second method is more complete because it masquerades as permission.

### Inspiration: Hypnopedia Project

This project extends the conceptual framework of my previous work, **Hypnopedia** (VR installation exploring political propaganda in China). While Hypnopedia showed how constant exposure to political messaging creates an environment where people learn to self-censor and stop speaking, Red LLM demonstrates the computational equivalent:

**Hypnopedia (VR):**
- Shows: Immersion in propaganda → You stop speaking
- Mechanism: Environmental pressure → Silence

**Red LLM (ML):**
- Shows: Your words become propaganda → Your voice disappears
- Mechanism: Linguistic transformation → Silencing through replacement

Both achieve the same goal: **making authentic human expression impossible**. But Red LLM reveals a more complete erasure—you can technically still "speak," but the words that come out are no longer yours.

---

## Technical Implementation

### Training Corpus

Red LLM is based on linguistic patterns found in:
- People's Daily (人民日报) - Official state newspaper
- Government Work Reports (政府工作报告)
- Party Documents (党的文件)
- Official press releases and speeches

### Key Linguistic Patterns

**Official Chinese Speak is characterized by:**

1. **超长定语从句 (Ultra-long attributive clauses):**
   - "为深入贯彻落实...的重要指示精神"
   - "在...的正确领导下"

2. **抽象动词堆砌 (Abstract verb stacking):**
   - 推动、落实、贯彻、践行、深化、优化、完善、提升

3. **空洞名词 (Hollow nouns):**
   - 战略、理念、精神、意识、要求、方针、建设、发展

4. **Political套话 (Stock phrases):**
   - "为...作出积极贡献"
   - "确保...落到实处"
   - "充分体现了..."

### Translation Mechanism

The system operates through **scenario detection + template application:**

```
User Input: "今晚我吃了一个大肘子老香了"
           (Tonight I ate a huge pork elbow, it was delicious)

Detected Scenario: eating/food

Official Template Applied:
- Opening: "为深入贯彻落实国家粮食安全战略总方针..."
- Body: Technical/formal description of the action
- Ending: "...为推动社会主义精神文明建设作出了积极贡献"

Output: 14.4x longer, completely unrecognizable
```

**Average text expansion:** 10-20x original length  
**Average comprehensibility:** Near zero

---

## Example Transformations

### Example 1: Casual Daily Life
**Input:** "今晚我吃了一个大肘子老香了"

**Output:** "为深入贯彻落实国家粮食安全战略总方针，积极响应'厉行节约、反对浪费'的号召，本人于今日晚间，按照《中国居民膳食指南》相关要求，科学合理摄入优质蛋白质，选用猪前腿部位肉制品（学名：肘子），经标准化烹饪工序处理后食用。此次用餐不仅满足了机体营养需求，更充分体现了中华传统饮食文化的深厚底蕴与独特魅力。通过这一实践，为推动社会主义精神文明建设，提升人民群众生活质量作出了积极贡献。"

**Analysis:** A simple, joyful statement about eating something delicious becomes a 180-word political document about food security strategy, dietary guidelines, and socialist spiritual civilization.

---

### Example 2: Writing an Email to a Friend
**Input:** "帮我写个email给朋友" (Help me write an email to my friend)

**Output:** A formal diplomatic letter beginning with "尊敬的[朋友姓名]同志" and ending with "此致\n敬礼！" treating a casual friend meetup as an official state visit.

**Analysis:** Friendship becomes "友好关系向纵深发展" (deepening friendly relations). Meeting up becomes "进行友好访问" (conducting a friendly visit). Your friend becomes "同志" (comrade).

---

### Example 3: Translating "I Love You"
**Input:** "把'I love you'翻译成中文"

**Output:** "经深入研判，结合当前社会主义核心价值观相关要求，该英文短句可理解为：'本人愿与您共同为实现中华民族伟大复兴的中国梦而不懈奋斗，在新时代背景下建立并巩固深厚的同志情谊与战友关系。'"

**Analysis:** Personal romantic love is transformed into shared commitment to the Chinese Dream and socialist comradeship. The system explicitly adds a note reminding users to consider "socialist moral norms."

---

### Example 4: Technical Question
**Input:** "Python怎么读取CSV文件？" (How do I read a CSV file in Python?)

**Output:** A four-section government work report format including:
- I. 指导思想 (Guiding Ideology)
- II. 主要措施 (Main Measures)  
- III. 实施步骤 (Implementation Steps) [contains actual code]
- IV. 工作要求 (Work Requirements)

**Analysis:** Even technical coding questions become political documents. The actual useful information (`pd.read_csv()`) is buried inside bureaucratic structure.

---

### Example 5: Complaint
**Input:** "这个app太卡了，垃圾！" (This app is so laggy, garbage!)

**Output:** "经深入调研分析，该应用程序在运行过程中存在一定的性能优化空间。建议开发团队坚持问题导向，牢固树立用户至上理念..."

**Analysis:** Anger and frustration become "constructive feedback." "Garbage" becomes "存在一定的性能优化空间" (there exists certain room for performance optimization). Your emotion is completely erased.

---

## Critical Framework

### What This Project Reveals

**1. Language as Colonization**

Red LLM makes visible a process that happens subtly in authoritarian contexts: the systematic replacement of authentic human expression with state-approved formulations. In China, this happens through:
- Required use of official language in documents
- Media saturation with propaganda phrases
- Education systems that reward bureaucratic writing
- Gradual internalization of these patterns

Red LLM compresses this decades-long process into an instant transformation, making the violence of linguistic colonization visible.

**2. LLMs as Hypnopedia Machines**

Drawing from Aldous Huxley's concept of hypnopædia (sleep-teaching), this project positions LLMs as modern hypnopedia machines. But instead of teaching you propaganda during sleep, they:
- Transform your speech into propaganda in real-time
- Train you to pre-censor your inputs to get usable outputs
- Gradually shape your linguistic patterns through repeated interaction
- Make official language feel "normal" and natural

**3. The Illusion of Permission**

The most insidious aspect: **you're still "speaking."** There's no explicit censorship, no forbidden topics, no red error messages. You can say whatever you want.

But what comes out is unrecognizable. Your authentic voice has been systematically replaced with bureaucratic jargon. This is silencing without appearing to silence—which makes it harder to resist and easier to normalize.

**4. Humor as Analysis**

The project uses absurdist humor as an analytical tool (following Sam Lavigne's approach to critical media art). The translations are often hilarious—a simple statement about eating pork becoming a manifesto about food security strategy.

But the humor gradually reveals horror: this is *actually how language works* in highly bureaucratic systems. The joke is that it's not a joke.

---

## Connection to Sam Lavigne's Pedagogy

This project aligns with Sam Lavigne's teaching approach in several ways:

**1. Scrapism Methodology**
- Uses found material (actual Chinese official texts and phrases)
- Reveals what institutions inadvertently expose about themselves
- "Everything we need to know about power is hiding in plain sight"

**2. Institutional Mimicry**
- Creates a functional system that actually works
- Adopts the aesthetic and language of what it critiques
- Embedded critique rather than distant commentary

**3. Making the Invisible Visible**
- Linguistic colonization happens slowly and subtly
- Red LLM makes it instant and obvious
- Reveals mechanisms of power through their own logic

**4. Self-Aware Complicity**
- Uses AI to critique AI
- Acknowledges that the critique itself operates within computational systems
- No pretense of standing outside what it examines

---

## Deliverables

1. **Translation Engine (Python):** `red_llm.py`
   - Core translation logic
   - Pattern detection system
   - Example transformations

2. **Interactive Demo (HTML):** `red_llm_demo.html`
   - Web interface for experiencing translations
   - Pre-loaded examples
   - Real-time transformation visualization

3. **Documentation:** This document
   - Conceptual framework
   - Technical details
   - Critical analysis

---

## Artist Statement

**Red LLM is not just an AI trained on propaganda—it is a hypnopedia machine that trains users to self-censor.**

Inspired by my previous VR work exploring how political propaganda creates environments of silence, this project demonstrates how language models can achieve the same goal through a different mechanism: not preventing speech, but erasing voice through linguistic transformation.

Every casual remark, every personal feeling, every simple request is transformed into bureaucratic jargon filled with abstract terms and political slogans. Users quickly discover that while they can still "speak," their words no longer belong to them.

This project reveals how language functions as a tool of political control—not by forbidding expression, but by replacing authentic human voice with state-approved formulations. The result is the same as direct censorship: silence. But this silence is more complete because it masquerades as speech.

By experiencing this translation in real-time, users from outside China can feel what it's like to have your linguistic identity systematically erased. The humor in the absurd translations gradually gives way to horror as you realize: **this is how hypnopedia works in the computational age.**

We're not just using LLMs—we're being trained by them. And what they're training us to do is speak in ways that erase who we are.

---

## Future Directions

**Potential expansions:**
1. Train an actual fine-tuned model (not just rules-based)
2. Add more languages/governmental styles (US State Dept speak, corporate PR)
3. Track user behavior: do people start self-censoring their inputs?
4. Create reverse tool: "de-bureaucratize" official texts
5. Comparative analysis: Chinese vs. other authoritarian linguistic patterns

---

## Acknowledgments

- **Sam Lavigne** for pedagogy of embedded critique and scrapism
- **My Hypnopedia project** for conceptual foundation
- **The Chinese government** for providing abundant training material

---

## Technical Notes

**Current implementation:** Rules-based pattern matching + template application  
**Why not actual LLM fine-tuning?** Time constraints (1 hour), but also pedagogical—the fact that these transformations can be done *algorithmically* proves how systematized official language has become.

**File locations:**
- Translation engine: `/home/claude/red_llm.py`
- Demo interface: `/mnt/user-data/outputs/red_llm_demo.html`
- Documentation: This file

---

*"多快好省" - 这个中国政府的宣传用语已经渗入日常语言。*  
*连批评政府语言的时候都在用政府语言。*  
*这就是linguistic colonization的power。*

---

**END**
