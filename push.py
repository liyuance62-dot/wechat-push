from datetime import date, datetime, timedelta, timezone
import json, os, urllib.parse, urllib.request
BJT=timezone(timedelta(hours=8)); INTERVIEW_END=date(2026,10,19); CMC_END=date(2026,11,14)
WORDS=['abandon 放弃','abstract 抽象的/摘要','abundant 丰富的','accelerate 加速','accessible 可获得的','accommodate 适应','accurate 准确的','acknowledge 承认','adapt 适应','adequate 足够的','advocate 提倡','allocate 分配','ambiguous 模棱两可的','annual 每年的','anticipate 预期','apparent 明显的','arbitrary 武断的','assess 评估','attribute 归因于','bias 偏见','coherent 连贯的','collaborate 合作','compile 汇编','comprehensive 全面的','conceive 构想','considerable 相当大的','constrain 限制','controversial 有争议的','crucial 关键的','decline 下降','demonstrate 证明','derive 推导','diminish 削弱','diverse 多样的','domestic 国内的','emerge 出现','empirical 实证的','enhance 增强','equivalent 等价的','explicit 明确的']
STOCK=[('机会成本','选择一个方案时放弃的最佳替代方案价值。'),('供求关系','价格受供给和需求共同影响。'),('通货膨胀','整体价格持续上升，货币购买力下降。'),('GDP','经济体生产的最终商品和服务总价值。'),('市盈率','股价与每股收益的比值。'),('市净率','股价与每股净资产的比值。'),('股息率','年度现金分红与股价的比值。'),('流动性','资产快速成交且不大幅影响价格的能力。'),('分散投资','把资金分配到不同资产以降低单一风险。'),('止损','判断失误时预先限制损失的纪律。')]
ENG=[('项目干系人','影响项目、受项目影响或认为会受影响的个人或组织。'),('项目范围','项目要完成的工作边界。'),('WBS工作分解结构','把目标拆成可管理、可估算、可验收的工作包。'),('里程碑','项目中的关键时间点。'),('关键路径','决定项目最短工期的活动链。'),('风险登记册','记录风险、概率、影响、责任人和应对措施。'),('挣值管理','同时分析项目进度与成本表现。'),('治理','通过权责、规则和监督保证项目运行。'),('项目组合','在战略层面统一管理多个项目。'),('项目后评价','项目结束后评估目标、效益和经验。')]
INTERVIEW=[('请用英文介绍你自己。','I am interested in project management and global governance. I hope to combine management knowledge with cross-cultural communication and practical problem-solving.'),('为什么选择这个基地班？','I chose this program because it connects project management with global governance. Its bilingual and international environment can improve my professional knowledge and communication skills.'),('你如何理解全球治理？','Global governance means that governments, organizations and stakeholders cooperate on issues that cross national borders. It requires shared rules, communication and responsibility.'),('工程管理和全球治理有什么关系？','Large projects involve governments, companies, communities and international partners. Good governance helps coordinate interests, manage risks and make projects sustainable.')]
CMC=[('若 f(x)=x^3-3x，求其单调区间。',"f'(x)=3(x^2-1)，在 (-∞,-1)、(1,+∞) 递增，在 (-1,1) 递减。"),('求 lim(x→0) sin x/x。','基本极限，结果为 1。'),('若矩阵 A 可逆，说明什么？','存在 A^-1 使 AA^-1=A^-1A=I，且 det(A)≠0。'),('求积分 ∫_0^1 2x dx。','原函数为 x^2，结果为 1。'),('等比数列前 n 项和？','S_n=a(1-q^n)/(1-q)。')]
def build_message(today=None):
 today=today or datetime.now(BJT).date(); i=max(0,(today-date(2026,10,16)).days); start=(i*10)%len(WORDS); ws=WORDS[start:start+10]+WORDS[:max(0,10-len(WORDS[start:start+10]))]; s='### 雅思单词10个\n'+'\n'.join('- '+x for x in ws)+'\n复查：'+('、'.join('第%d天'%x for x in [1,2,4,7,15,30] if i>=x) or '昨天词汇')+'\n\n'; a,b=STOCK[i%len(STOCK)]; s+=f'### 股市概念\n**{a}**：{b}\n仅供学习，不构成投资建议。\n\n'; a,b=ENG[i%len(ENG)]; s+=f'### 工程管理概念\n**{a}**：{b}\n\n';
 if today<=INTERVIEW_END: q,a=INTERVIEW[i%len(INTERVIEW)]; s+=f'### 双语面试\n问题：{q}\n参考回答：{a}\n练习：朗读3遍并结合个人经历改写。\n\n'
 if today<=CMC_END: q,a=CMC[i%len(CMC)]; s+=f'### CMC\n题目：{q}\n提示：{a}\n'
 return '每日学习简报｜'+today.strftime('%m月%d日'),s
def main():
 key=os.environ.get('SERVERCHAN_SENDKEY','').strip()
 if not key: raise RuntimeError('未设置 SERVERCHAN_SENDKEY')
 title,body=build_message(); url='https://sctapi.ftqq.com/'+urllib.parse.quote(key,safe='')+'.send'; req=urllib.request.Request(url,data=urllib.parse.urlencode({'title':title,'desp':body}).encode(),method='POST')
 with urllib.request.urlopen(req,timeout=30) as r: result=json.loads(r.read().decode())
 if result.get('code')!=0: raise RuntimeError(result)
 print('推送成功：'+title)
if __name__=='__main__': main()
