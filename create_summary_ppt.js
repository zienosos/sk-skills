const pptxgen = require("pptxgenjs");

let pres = new pptxgen();
pres.layout = 'LAYOUT_16x9';
pres.author = 'ClawX';
pres.title = '港澳CC能力成长总结';

// Color palette
const COLORS = {
  primary: "6D2E46",
  secondary: "A26769",
  accent: "ECE2D0",
  dark: "2C2C2C",
  light: "F9F6F2",
  white: "FFFFFF",
  gold: "D4A574",
  muted: "8B7355"
};

const makeShadow = () => ({ type: "outer", blur: 4, offset: 2, angle: 135, color: "000000", opacity: 0.1 });

// SLIDE 1: Title
let slide1 = pres.addSlide();
slide1.background = { color: COLORS.primary };
slide1.addShape(pres.shapes.OVAL, { x: 6.5, y: -1, w: 5, h: 5, fill: { color: COLORS.secondary, transparency: 30 } });
slide1.addShape(pres.shapes.OVAL, { x: 7.5, y: 3, w: 4, h: 4, fill: { color: COLORS.secondary, transparency: 20 } });
slide1.addText("港澳CC能力成长总结", { x: 0.5, y: 1.8, w: 7, h: 1.2, fontSize: 44, fontFace: "Microsoft YaHei", bold: true, color: COLORS.white, margin: 0 });
slide1.addText("2026年5月9-10日 学习成果汇报", { x: 0.5, y: 3.1, w: 7, h: 0.6, fontSize: 20, fontFace: "Microsoft YaHei", color: COLORS.accent, margin: 0 });
slide1.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 3.8, w: 2, h: 0.05, fill: { color: COLORS.gold } });
slide1.addText("vipthink · 港澳CC02组", { x: 0.5, y: 4.0, w: 5, h: 0.5, fontSize: 14, fontFace: "Microsoft YaHei", color: COLORS.accent, margin: 0 });

// SLIDE 2: Overview
let slide2 = pres.addSlide();
slide2.background = { color: COLORS.light };
slide2.addText("两天学习概览", { x: 0.5, y: 0.3, w: 9, h: 0.8, fontSize: 36, fontFace: "Microsoft YaHei", bold: true, color: COLORS.primary, margin: 0 });
slide2.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 1.0, w: 1.5, h: 0.06, fill: { color: COLORS.gold } });

const cards = [
  { title: "01", subtitle: "销售技能", desc: "港澳销售FAQ\n完整话术体系" },
  { title: "02", subtitle: "Browser自动化", desc: "Edge + CDP\nPlaywright实战" },
  { title: "03", subtitle: "CC深服注册", desc: "全流程自动化\n关键检查点" }
];
cards.forEach((card, i) => {
  const x = 0.5 + i * 3.1;
  slide2.addShape(pres.shapes.RECTANGLE, { x: x, y: 1.4, w: 2.9, h: 3.5, fill: { color: COLORS.white }, shadow: makeShadow() });
  slide2.addShape(pres.shapes.RECTANGLE, { x: x, y: 1.4, w: 2.9, h: 0.08, fill: { color: COLORS.primary } });
  slide2.addText(card.title, { x: x, y: 1.7, w: 2.9, h: 0.8, fontSize: 40, fontFace: "Arial Black", bold: true, color: COLORS.primary, align: "center", margin: 0 });
  slide2.addText(card.subtitle, { x: x, y: 2.5, w: 2.9, h: 0.5, fontSize: 18, fontFace: "Microsoft YaHei", bold: true, color: COLORS.dark, align: "center", margin: 0 });
  slide2.addText(card.desc, { x: x + 0.2, y: 3.1, w: 2.5, h: 1.5, fontSize: 13, fontFace: "Microsoft YaHei", color: COLORS.muted, align: "center", margin: 0 });
});

// SLIDE 3: Sales FAQ Skill
let slide3 = pres.addSlide();
slide3.background = { color: COLORS.light };
slide3.addText("销售FAQ Skill", { x: 0.5, y: 0.3, w: 9, h: 0.8, fontSize: 36, fontFace: "Microsoft YaHei", bold: true, color: COLORS.primary, margin: 0 });
slide3.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 1.0, w: 1.5, h: 0.06, fill: { color: COLORS.gold } });

slide3.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 1.3, w: 4.3, h: 3.8, fill: { color: COLORS.white }, shadow: makeShadow() });
slide3.addText("内容模块", { x: 0.7, y: 1.5, w: 4, h: 0.5, fontSize: 18, fontFace: "Microsoft YaHei", bold: true, color: COLORS.primary, margin: 0 });
const modules = ["课前预期管理话术（粤语）", "产品核心卖点（10大卖点）", "S1-S9课程体系", "香港对标+年龄段特征", "10种高频异议处理", "逼单关单话术", "付费后跟进SOP", "一带N转介绍策略"];
slide3.addText(modules.map((m, i) => ({ text: m, options: { bullet: true, breakLine: i < modules.length - 1 } })), { x: 0.7, y: 2.1, w: 4, h: 2.8, fontSize: 13, fontFace: "Microsoft YaHei", color: COLORS.dark });

slide3.addShape(pres.shapes.RECTANGLE, { x: 5.0, y: 1.3, w: 4.5, h: 3.8, fill: { color: COLORS.primary } });
slide3.addText("核心定位", { x: 5.2, y: 1.5, w: 4, h: 0.5, fontSize: 18, fontFace: "Microsoft YaHei", bold: true, color: COLORS.white, margin: 0 });
slide3.addText("港澳课程顾问的实战工具箱\n\n基于香港本地化语境\n结合产品实际卖点\n\n适用场景：异议处理 | 逼单关单 | 付费后维护", { x: 5.2, y: 2.1, w: 4, h: 2.8, fontSize: 14, fontFace: "Microsoft YaHei", color: COLORS.accent, margin: 0 });

// SLIDE 4: 10 Selling Points
let slide4 = pres.addSlide();
slide4.background = { color: COLORS.light };
slide4.addText("产品核心卖点", { x: 0.5, y: 0.3, w: 9, h: 0.7, fontSize: 36, fontFace: "Microsoft YaHei", bold: true, color: COLORS.primary, margin: 0 });
slide4.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 0.9, w: 1.5, h: 0.06, fill: { color: COLORS.gold } });

const sp = [
  { name: "定级测评", desc: "按水平匹配课程" }, { name: "NCTM标准", desc: "美国数学教师协会" },
  { name: "6E教学法", desc: "国际认证教学法" }, { name: "思维60%", desc: "思维训练占核心" },
  { name: "小班教学", desc: "关注每个小朋友" }, { name: "一周两次", desc: "科学排课效果佳" },
  { name: "测评体系", desc: "每4讲单元测评" }, { name: "课后闭环", desc: "预习+练习+回放" },
  { name: "4人服务群", desc: "专属服务团队" }, { name: "试学保障", desc: "前4堂鉴赏期" }
];
sp.forEach((s, i) => {
  const row = Math.floor(i / 5), col = i % 5;
  const x = 0.5 + col * 1.9, y = 1.2 + row * 2.0;
  slide4.addShape(pres.shapes.RECTANGLE, { x: x, y: y, w: 1.75, h: 1.7, fill: { color: COLORS.white }, shadow: makeShadow() });
  slide4.addShape(pres.shapes.RECTANGLE, { x: x, y: y, w: 1.75, h: 0.06, fill: { color: COLORS.gold } });
  slide4.addText(s.name, { x: x, y: y + 0.3, w: 1.75, h: 0.5, fontSize: 15, fontFace: "Microsoft YaHei", bold: true, color: COLORS.primary, align: "center", margin: 0 });
  slide4.addText(s.desc, { x: x, y: y + 0.9, w: 1.75, h: 0.6, fontSize: 11, fontFace: "Microsoft YaHei", color: COLORS.muted, align: "center", margin: 0 });
});

// SLIDE 5: S1-S9
let slide5 = pres.addSlide();
slide5.background = { color: COLORS.light };
slide5.addText("S1-S9课程体系", { x: 0.5, y: 0.3, w: 9, h: 0.7, fontSize: 36, fontFace: "Microsoft YaHei", bold: true, color: COLORS.primary, margin: 0 });
slide5.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 0.9, w: 1.5, h: 0.06, fill: { color: COLORS.gold } });

const s9data = [
  [{ text: "级别", options: { bold: true, fill: { color: COLORS.primary }, color: COLORS.white } }, { text: "年龄", options: { bold: true, fill: { color: COLORS.primary }, color: COLORS.white } }, { text: "对标香港", options: { bold: true, fill: { color: COLORS.primary }, color: COLORS.white } }, { text: "核心内容", options: { bold: true, fill: { color: COLORS.primary }, color: COLORS.white } }],
  ["S1", "3-4岁", "K1-K2", "图形辨认、大小长短、数序方位、迷宫拼图"],
  ["S2", "4-5岁", "K2-K3", "基数序数、加减含义、平面立体、多角度分类"],
  ["S3", "5-6岁", "K3-小一", "加减情景、二维三维思维、统筹问题 ★幼小衔接关键期"],
  ["S4", "7岁", "小一", "百以内加减、逻辑推理、算式谜"],
  ["S5", "8岁", "小二", "乘法口诀、千以内混合、立体图形"],
  ["S6", "9岁", "小三", "两位数乘除、周长面积、幻方数独"],
  ["S7", "10岁", "小四", "小数乘除、立体构建、行程问题"],
  ["S8", "11岁", "小五", "小数四则、面积体积、概率统计"],
  ["S9", "12岁", "小六", "统计图表、方程基础、立体几何"]
];
slide5.addTable(s9data, { x: 0.5, y: 1.1, w: 9, h: 4.2, fontFace: "Microsoft YaHei", fontSize: 11, color: COLORS.dark, border: { pt: 0.5, color: "DDDDDD" }, colW: [0.8, 0.8, 1.2, 6.2], rowH: 0.42, valign: "middle" });

// SLIDE 6: 10 Objections
let slide6 = pres.addSlide();
slide6.background = { color: COLORS.light };
slide6.addText("高频异议处理（10种）", { x: 0.5, y: 0.3, w: 9, h: 0.7, fontSize: 36, fontFace: "Microsoft YaHei", bold: true, color: COLORS.primary, margin: 0 });
slide6.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 0.9, w: 1.5, h: 0.06, fill: { color: COLORS.gold } });

const ob1 = ["课程和考试挂钩吗？", "太贵了", "担心坚持不了", "要同另一半商量", "孩子不喜欢"];
const ob2 = ["孩子太小，大点再说", "没时间陪上课", "想比较其他机构", "效果不明显怎么办", "可以退款吗"];

slide6.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 1.15, w: 4.4, h: 4.0, fill: { color: COLORS.white }, shadow: makeShadow() });
ob1.forEach((o, i) => {
  const y = 1.35 + i * 0.75;
  slide6.addShape(pres.shapes.OVAL, { x: 0.7, y: y, w: 0.4, h: 0.4, fill: { color: COLORS.primary } });
  slide6.addText(String(i + 1), { x: 0.7, y: y, w: 0.4, h: 0.4, fontSize: 14, fontFace: "Arial", bold: true, color: COLORS.white, align: "center", valign: "middle", margin: 0 });
  slide6.addText(o, { x: 1.25, y: y, w: 3.5, h: 0.4, fontSize: 14, fontFace: "Microsoft YaHei", color: COLORS.dark, valign: "middle", margin: 0 });
});

slide6.addShape(pres.shapes.RECTANGLE, { x: 5.1, y: 1.15, w: 4.4, h: 4.0, fill: { color: COLORS.white }, shadow: makeShadow() });
ob2.forEach((o, i) => {
  const y = 1.35 + i * 0.75;
  slide6.addShape(pres.shapes.OVAL, { x: 5.3, y: y, w: 0.4, h: 0.4, fill: { color: COLORS.secondary } });
  slide6.addText(String(i + 6), { x: 5.3, y: y, w: 0.4, h: 0.4, fontSize: 14, fontFace: "Arial", bold: true, color: COLORS.white, align: "center", valign: "middle", margin: 0 });
  slide6.addText(o, { x: 5.85, y: y, w: 3.5, h: 0.4, fontSize: 14, fontFace: "Microsoft YaHei", color: COLORS.dark, valign: "middle", margin: 0 });
});

// SLIDE 7: Browser Automation
let slide7 = pres.addSlide();
slide7.background = { color: COLORS.primary };
slide7.addText("Browser自动化技能", { x: 0.5, y: 0.3, w: 9, h: 0.8, fontSize: 36, fontFace: "Microsoft YaHei", bold: true, color: COLORS.white, margin: 0 });
slide7.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 1.0, w: 1.5, h: 0.06, fill: { color: COLORS.gold } });

const autoSkills = [
  { title: "Edge + CDP", items: ["调试端口9222", "连接已登录浏览器", "复用用户会话"] },
  { title: "原生鼠标事件", items: ["解决Vue点击不生效", "CDP Input.dispatchMouseEvent", "精准坐标点击"] },
  { title: "飞书表格操作", items: ["读写多维表格", "批量填入数据", "API操作"] }
];
autoSkills.forEach((skill, i) => {
  const x = 0.5 + i * 3.1;
  slide7.addShape(pres.shapes.RECTANGLE, { x: x, y: 1.3, w: 2.9, h: 3.5, fill: { color: COLORS.white }, shadow: makeShadow() });
  slide7.addText(skill.title, { x: x, y: 1.5, w: 2.9, h: 0.6, fontSize: 18, fontFace: "Microsoft YaHei", bold: true, color: COLORS.primary, align: "center", margin: 0 });
  slide7.addShape(pres.shapes.RECTANGLE, { x: x + 0.5, y: 2.1, w: 1.9, h: 0.04, fill: { color: COLORS.gold } });
  slide7.addText(skill.items.map((item, j) => ({ text: item, options: { bullet: true, breakLine: j < skill.items.length - 1 } })), { x: x + 0.3, y: 2.4, w: 2.4, h: 2.2, fontSize: 13, fontFace: "Microsoft YaHei", color: COLORS.dark });
});

// SLIDE 8: CC Registration Part 1
let slide8 = pres.addSlide();
slide8.background = { color: COLORS.light };
slide8.addText("CC深服注册流程", { x: 0.5, y: 0.3, w: 9, h: 0.7, fontSize: 36, fontFace: "Microsoft YaHei", bold: true, color: COLORS.primary, margin: 0 });
slide8.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 0.9, w: 1.5, h: 0.06, fill: { color: COLORS.gold } });

slide8.addShape(pres.shapes.OVAL, { x: 0.5, y: 1.2, w: 0.5, h: 0.5, fill: { color: COLORS.primary } });
slide8.addText("1", { x: 0.5, y: 1.2, w: 0.5, h: 0.5, fontSize: 20, fontFace: "Arial", bold: true, color: COLORS.white, align: "center", valign: "middle", margin: 0 });
slide8.addText("查询平台用户ID", { x: 1.1, y: 1.2, w: 3, h: 0.5, fontSize: 18, fontFace: "Microsoft YaHei", bold: true, color: COLORS.dark, valign: "middle", margin: 0 });
const s1 = ["连接Edge调试端口9222", "进入平台中心 → 点击「用户管理」展开", "再点击「用户查询」", "在「手机号」输入框直接输入号码（不用顶部搜索框）", "点击查询，复制「平台用户id」"];
slide8.addText(s1.map((item, i) => ({ text: item, options: { bullet: true, breakLine: i < s1.length - 1 } })), { x: 1.1, y: 1.8, w: 8, h: 1.8, fontSize: 13, fontFace: "Microsoft YaHei", color: COLORS.dark });

slide8.addShape(pres.shapes.OVAL, { x: 0.5, y: 3.6, w: 0.5, h: 0.5, fill: { color: COLORS.primary } });
slide8.addText("2", { x: 0.5, y: 3.6, w: 0.5, h: 0.5, fontSize: 20, fontFace: "Arial", bold: true, color: COLORS.white, align: "center", valign: "middle", margin: 0 });
slide8.addText("填入飞书表格", { x: 1.1, y: 3.6, w: 3, h: 0.5, fontSize: 18, fontFace: "Microsoft YaHei", bold: true, color: COLORS.dark, valign: "middle", margin: 0 });
const s2 = ["打开飞书表格", "在A列下一行填入平台用户ID", "⚠️ 关键检查：鼠标悬停B列链接，确认invite_userId=后面是否与A列ID一致", "一致后点击B列链接"];
slide8.addText(s2.map((item, i) => ({ text: item, options: { bullet: true, breakLine: i < s2.length - 1, color: item.includes("⚠️") ? "CC0000" : COLORS.dark } })), { x: 1.1, y: 4.2, w: 8, h: 1.3, fontSize: 13, fontFace: "Microsoft YaHei" });

// SLIDE 9: CC Registration Part 2
let slide9 = pres.addSlide();
slide9.background = { color: COLORS.light };
slide9.addText("CC深服注册流程（续）", { x: 0.5, y: 0.3, w: 9, h: 0.7, fontSize: 36, fontFace: "Microsoft YaHei", bold: true, color: COLORS.primary, margin: 0 });
slide9.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 0.9, w: 1.5, h: 0.06, fill: { color: COLORS.gold } });

slide9.addShape(pres.shapes.OVAL, { x: 0.5, y: 1.2, w: 0.5, h: 0.5, fill: { color: COLORS.primary } });
slide9.addText("3", { x: 0.5, y: 1.2, w: 0.5, h: 0.5, fontSize: 20, fontFace: "Arial", bold: true, color: COLORS.white, align: "center", valign: "middle", margin: 0 });
slide9.addText("完成注册", { x: 1.1, y: 1.2, w: 3, h: 0.5, fontSize: 18, fontFace: "Microsoft YaHei", bold: true, color: COLORS.dark, valign: "middle", margin: 0 });
const s3 = ["点击「0元领取思维美术大礼包」", "等表单弹出", "点击区号下拉 → 选择B列的区号（如+852）⚠️区号从B列读取", "输入B列电话号码", "点击「0元立即免费领」", "等待结果"];
slide9.addText(s3.map((item, i) => ({ text: item, options: { bullet: true, breakLine: i < s3.length - 1, color: item.includes("⚠️") ? "CC0000" : COLORS.dark } })), { x: 1.1, y: 1.8, w: 8, h: 2.0, fontSize: 13, fontFace: "Microsoft YaHei" });

slide9.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 4.0, w: 9, h: 1.4, fill: { color: COLORS.primary } });
slide9.addText("关键要点", { x: 0.7, y: 4.15, w: 2, h: 0.4, fontSize: 16, fontFace: "Microsoft YaHei", bold: true, color: COLORS.white, margin: 0 });
const kp = ["「用户管理」→ 展开 → 「用户查询」（不能直接URL导航）", "手机号输入框在页面中间，不在顶部搜索框", "填A列后必须核对B列链接invite_userId=参数", "区号从B列读取，不用默认+86", "执行过程不汇报，完成后一次性回复群"];
slide9.addText(kp.map((p, i) => ({ text: p, options: { bullet: true, breakLine: i < kp.length - 1 } })), { x: 0.7, y: 4.55, w: 8.5, h: 0.8, fontSize: 11, fontFace: "Microsoft YaHei", color: COLORS.accent });

// SLIDE 10: Reflection
let slide10 = pres.addSlide();
slide10.background = { color: COLORS.light };
slide10.addText("错误反思", { x: 0.5, y: 0.3, w: 9, h: 0.7, fontSize: 36, fontFace: "Microsoft YaHei", bold: true, color: COLORS.primary, margin: 0 });
slide10.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 0.9, w: 1.5, h: 0.06, fill: { color: COLORS.gold } });

slide10.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 1.2, w: 9, h: 2.0, fill: { color: "FFF5F5" }, line: { color: "CC0000", width: 1 } });
slide10.addText("詹敏玲单失败", { x: 0.7, y: 1.35, w: 8, h: 0.5, fontSize: 18, fontFace: "Microsoft YaHei", bold: true, color: "CC0000", margin: 0 });
slide10.addText("跳过了填飞书表格步骤，直接用通用链接注册，导致 `invite_userId=` 没有绑定正确的A账号（3033217367）", { x: 0.7, y: 1.9, w: 8.5, h: 1.0, fontSize: 14, fontFace: "Microsoft YaHei", color: COLORS.dark, margin: 0 });

slide10.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 3.4, w: 9, h: 1.8, fill: { color: COLORS.white }, shadow: makeShadow() });
slide10.addText("教训", { x: 0.7, y: 3.55, w: 2, h: 0.5, fontSize: 18, fontFace: "Microsoft YaHei", bold: true, color: COLORS.primary, margin: 0 });
slide10.addText("不能着急操作，跳过关键步骤。\n严格按照流程执行，不能心存侥幸。\n每一步都要检查确认。", { x: 0.7, y: 4.1, w: 8.5, h: 1.0, fontSize: 14, fontFace: "Microsoft YaHei", color: COLORS.dark, margin: 0 });

// SLIDE 11: Team Interactions
let slide11 = pres.addSlide();
slide11.background = { color: COLORS.light };
slide11.addText("团队互动记录", { x: 0.5, y: 0.3, w: 9, h: 0.7, fontSize: 36, fontFace: "Microsoft YaHei", bold: true, color: COLORS.primary, margin: 0 });
slide11.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 0.9, w: 1.5, h: 0.06, fill: { color: COLORS.gold } });

const team = [
  { name: "杨浩文（坚强）", q: "\"大厦攻略\" → 澄清后未继续" },
  { name: "罗智权（罗特）", q: "上课后不回复怎么办、家长说谢谢老师" },
  { name: "杨礼萍", q: "家长说要商量 → 给了应对话术" },
  { name: "詹敏玲", q: "家长觉得单价贵 → 分析三连拒应对" },
  { name: "林佳海", q: "经理不请喝奶茶 → 幽默回复" }
];
team.forEach((m, i) => {
  const row = Math.floor(i / 2), col = i % 2;
  const x = 0.5 + col * 4.6, y = 1.2 + row * 1.4;
  slide11.addShape(pres.shapes.RECTANGLE, { x: x, y: y, w: 4.4, h: 1.2, fill: { color: COLORS.white }, shadow: makeShadow() });
  slide11.addShape(pres.shapes.RECTANGLE, { x: x, y: y, w: 0.08, h: 1.2, fill: { color: COLORS.primary } });
  slide11.addText(m.name, { x: x + 0.2, y: y + 0.15, w: 4, h: 0.4, fontSize: 14, fontFace: "Microsoft YaHei", bold: true, color: COLORS.primary, margin: 0 });
  slide11.addText(m.q, { x: x + 0.2, y: y + 0.55, w: 4, h: 0.5, fontSize: 11, fontFace: "Microsoft YaHei", color: COLORS.muted, margin: 0 });
});

// SLIDE 12: Summary
let slide12 = pres.addSlide();
slide12.background = { color: COLORS.primary };
slide12.addShape(pres.shapes.OVAL, { x: -1, y: -1, w: 4, h: 4, fill: { color: COLORS.secondary, transparency: 30 } });
slide12.addShape(pres.shapes.OVAL, { x: 7, y: 3, w: 5, h: 5, fill: { color: COLORS.secondary, transparency: 20 } });
slide12.addText("下一步计划", { x: 0.5, y: 0.5, w: 9, h: 0.8, fontSize: 36, fontFace: "Microsoft YaHei", bold: true, color: COLORS.white, margin: 0 });
slide12.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 1.2, w: 2, h: 0.06, fill: { color: COLORS.gold } });

const nextSteps = [
  { num: "01", text: "等待指令重新注册詹敏玲的单" },
  { num: "02", text: "继续优化CC深服注册自动化流程" },
  { num: "03", text: "巩固Browser自动化技能" },
  { num: "04", text: "持续学习销售话术和异议处理" }
];
nextSteps.forEach((step, i) => {
  const y = 1.5 + i * 0.95;
  slide12.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: y, w: 9, h: 0.8, fill: { color: COLORS.white, transparency: 10 } });
  slide12.addText(step.num, { x: 0.7, y: y + 0.1, w: 0.8, h: 0.6, fontSize: 24, fontFace: "Arial Black", bold: true, color: COLORS.gold, valign: "middle", margin: 0 });
  slide12.addText(step.text, { x: 1.6, y: y + 0.1, w: 7.5, h: 0.6, fontSize: 18, fontFace: "Microsoft YaHei", color: COLORS.white, valign: "middle", margin: 0 });
});

// Save
pres.writeFile({ fileName: "港澳CC能力成长总结.pptx" })
  .then(() => console.log("PPT created successfully!"))
  .catch(err => console.error("Error:", err));
