# Rico 口播与拍屏视频制作 Skill

为短视频制作提供可复用的协作流程：**露脸口播、手机拍屏/录屏讲解、混合模式**。ChatCut负责主剪辑、字幕、声音和最终导出，原生可编辑源码按讲述创作MG动画；成片、封面、发布准备、复盘与归档在同一流程中接续。

本仓库是轻量公开分发版，当前 `main` 为 **v0.7.0 / 来源技能修订62**。它提供工作流和辅助脚本，实际视频处理需要使用者自己的工具、素材及授权。露脸与手机单源拍屏已有制作案例；混合、双源同步、稳像/去频闪和自动跟踪仍按具体素材验证。

发布环节首先检测独立的蚁小二 `yixiaoer` 技能：有则直接调用，没有则先安装、核验后继续发布。剪辑端提前备齐最终MP4及SHA、独立封面、分平台文案、账号与发布设置、成片审核记录，汇总到本条 `发布准备/发布交接.md`。两个技能保持独立，蚁小二的发布实现和使用者认证配置不包含在本仓库中。

## 暗黑水彩封面与随镜题字

先读[制作步骤与三种比例原图](skills/rico-short-video/references/brush.md)。结合口播词头、实拍构图和手势生成透明毛笔大字，在手机尺寸核对实际出片。下列封面仅供设计参考。

<img src="skills/rico-short-video/assets/covers/watercolor-3x4.png" height="150" alt="暗黑水彩封面 3x4">
<img src="skills/rico-short-video/assets/covers/watercolor-4x3.png" height="150" alt="暗黑水彩封面 4x3">
<img src="skills/rico-short-video/assets/covers/watercolor-16x9.png" height="150" alt="暗黑水彩封面 16x9">

## 版本沿革

v0.6.0 加入现场展示优先与视效钩子两种开场、口播约3秒画面变化与最长5秒镜头检查、Product Beam字幕配方、动作音效记录和D头像对话气泡片尾复用。镜头及素材关卡绑定实际输出和当前主分镜，延续肤色高光、同源单声单字幕、模块修改与依赖归档流程。详见[制作入口](skills/rico-short-video/references/next-video.md)、[开场设计](skills/rico-short-video/references/opening-hook-design.md)和[镜头检查](skills/rico-short-video/references/motion-review.md)。

v0.6.3 增加[口播动效三阶段检查](skills/rico-short-video/references/motion-review.md#口播动效三阶段检查)。先按实拍和口播重音设计大字与图标，再用开场、正文、结尾编码短样验证，交付前对照全片构图与实际运动。

v0.6.5 将「穿越数字 6 × 紫色漫画接力」设为 Rico 后续短视频的统一片尾。参考库包含[已批准的独立视频](skills/rico-short-video/references/outros/rico-six-comic-v3/outro.mp4)与[转场接入说明](skills/rico-short-video/references/fixed-outro.md)。

v0.6.4 加入[软件应用图标验收](skills/rico-short-video/references/motion-review.md#软件应用图标验收)。主动展示的应用图标作为镜头视觉重点放大，随口播亮相，并在手机尺寸下复核短样和成片。

v0.6.2 增加[拍屏短视频制作与验收](skills/rico-short-video/references/screen-short-review.md)。从整条原片挑首镜，用全幅实拍承载开场和正文的大字动效，配动作音效与低位配乐，在主剪前、实际编码短样和成片交付三个阶段核查。同步 Codex 独立构图封面与真实素材交接。

## 安装

在Codex中发送：

> 请从 https://github.com/superslash-rico/rico-short-video 安装 skills/rico-short-video 到我的用户级技能目录，并按 resources.md 初始化本机状态。先检查已有同名技能，不覆盖维护版或本机修改。

也可使用已安装的skill-installer，让它从仓库的`skills/rico-short-video`路径安装。安装后在下一轮任务调用`$rico-short-video`；若当前客户端未刷新技能列表，重新启动后核对。

首次初始化与结构检查：

```text
python3 <技能目录>/scripts/setup_local.py
python3 <技能目录>/scripts/verify_resources.py
```

需要Python 3.10或更新版本。ChatCut、当前原生MG运行环境及素材采集所需的浏览器能力需各自准备；发布时按下述流程接入独立蚁小二技能；新制作不需要MotionGit模板库。旧工程恢复才核对旧模板许可；安装Skill不继承维护者的登录、Key或付费权限。

## 使用

- **露脸口播：**“用 $rico-short-video 制作这个主题，先写两分钟内逐字稿。”
- **已拍原片：**“用 $rico-short-video 剪这条原片，重点保留……，两分钟以内。”
- **拍屏讲解：**“这是后置手机拍电脑屏幕、边拍边讲的素材，按实际操作和结果剪辑。”
- **混合素材：**“这里有露脸和屏幕演示两类原片，根据内容安排。”

助手先查看实际原片并选择模式。已有原片直接进入分析和剪辑，不倒补写稿审批。纯拍屏不强加人物窗；混合按真实覆盖区间处理，不能循环或冻结短露脸素材假装全程出镜。

露脸开场按内容选择现场展示优先或视效钩子。现场与背后大屏承担信息时先约3秒全幅展示，再用保留背景的矩形人物窗进入动画。口播适用区间约3秒有一次有效画面变化，最长镜头5秒，纯拍屏连续操作与必要阅读在任务中记录适用节奏。缩窗/资料组合需背景时用同源视频加轻色罩。手机观看要看清真实目标，拍屏保护输入、反馈、等待、结果和解释的关系，无口播等待压缩或加速需据实标注。

拍屏先按原声和操作事件剪辑，保护按钮、反馈、结果和字幕。整片以拍屏为主时，先从整条原片挑首镜，用全幅实拍和大字动效展示，按计划、编码短样、成片三阶段核查。旧MotionGit去底/VP9 alpha案例只用于历史工程恢复，不证明新方法的透明烘焙能力。设备播报与配乐、动作音效分开处理。详见[拍屏制作流程](skills/rico-short-video/references/screen-explainer.md)及[公开方法摘要](skills/rico-short-video/references/data/first-screen-case.json)。

封面先实看随包同画幅暗黑水彩原图，用 Codex 内置生图完成画面和题字。默认按 16:9、3:4、4:3 独立构图，逐张检查文字和手机缩略图。视频不露脸，也可以在实际肖像许可内设计本人封面；安装本技能不会继承维护者的肖像授权。

Rico本人明确审核本次最终视频通过后，助手将准备好的发布包与已有授权交给独立蚁小二技能，沿用已确认的平台、本人账号和发布设置完成上传、文案封面适配、最终提交与结果核对。已有技能直接调用，缺失先安装再继续；不重复索取同一发布权限。其他使用者按自己的明确授权执行。当前用户要求草稿、暂停或指定排期时依其范围处理。用户明确说任务完成后，再核验依赖、清理过程文件并归档。详见[发布交接与准备清单](skills/rico-short-video/references/publishing.md)。

为 Rico 剪辑时运行 python3 skills/rico-short-video/scripts/fixed_outro.py --cut-frame 644 --fps 30，按本条实际切点和帧率替换参数。先把数字 6 的收拢动画和前置音效叠到正文末尾，再播 92 帧的独立片尾。新安装无需旧头像和私人目录。其他讲述者请使用自己的结尾。详见[片尾复用](skills/rico-short-video/references/fixed-outro.md)。

## 更新给同事

让同事在Codex中发送：

> 请从同一个仓库检查Rico视频Skill的新版本；先备份本机修改，保留我的profile、个人模板和项目原片，再更新适用的公开版文件。正在制作的视频记录原版本，升级前先核对影响。

本仓库的Git标签与[Releases](https://github.com/superslash-rico/rico-short-video/releases)标记正式版本。可指定标签安装；`main`代表当前维护分支。安装工具若提示目标已存在，不把重装当成升级，也不先删除用户目录。

同事反馈先放本条复盘或改进建议；维护者审核、去除私人资料并验证后再发布。公共仓库更新与本机Skill自我迭代是不同动作，不自动将原片、用户对话或内部课程上传到公共仓库。

## 可选：作为Codex插件分发

仓库包含可移植`plugin.json`、兼容`.codex-plugin/plugin.json`及市场目录。在支持自定义市场的客户端可添加：

```text
codex plugin marketplace add superslash-rico/rico-short-video
```

随后按当前客户端界面安装。市场刷新入口：

```text
codex plugin marketplace upgrade rico-skills
```

具体支持与刷新行为以客户端为准，首次安装/升级应在新会话核对。直接Skill安装与插件安装选择一种，避免同名重复。

参考：[OpenAI技能文档](https://learn.chatgpt.com/docs/build-skills)、[插件与仓库市场](https://developers.openai.com/plugins/build/plugins)。

## 动画前的素材准备

固定顺序是：**真实网络/已给素材 → 精致透明PNG → 代码逻辑文字**。先理解实际讲述与操作，再按收益找真实视频、音频、照片、软件功能截图和官方图标；不足时生成帮助理解、主体完整、边缘干净的透明PNG；代码负责准确标签、逻辑和关系。代码合成与相机不属于第三级内容替代。

选定素材统一在MG中呈现，围绕当前语音/事件设计镜头、透视/前后层次、视差和真实视频动态，按360–390像素宽检查阅读。已有清楚录屏可直接作为第一级，短透明提示不强制变成全屏3D或人物窗；局部字幕等任务保持原范围。

素材计划与当前主分镜绑定。批量制作前检查实际检索/原片检查、来源、文件摘要、透明PNG和镜头计划；交付再核对实际使用、原生绑定、输出与手机阅读证据。检查器不代替素材真伪、许可、观看/听审或审美判断。详见[素材准备](skills/rico-short-video/references/material-preparation.md)及[本次验证范围](skills/rico-short-video/references/data/material-preparation-validation.json)。

## 当前动画与声音标准

专业MG采用完整工程画幅：深紫黑`#0C0A14`、清楚而克制的点阵、中部横向淡紫微光；点阵在主体下层，弱跟随实际镜头，纸面始终不透明。用纸面材质、厚度、阴影、透视与前后关系建立空间，不添加复杂舞台或顶底遮挡带。

先理解讲述、设计完整场景，再精修对象的前态/变化/结果，分别编排摄影机和对象。横竖屏共享工艺与质量，分别构图、取景、避让真人；保留短视频原人物窗口和其它剪辑流程。已有认可的同内容横竖基准和完整竖屏案例；随包纯MG研究代码不含人物、音轨或真实截图。

字幕继续原生可编辑，保留准确原文和时码，以字级和重点提高设计感；MG不放常驻Rico角标。提到具体软件时主动取得官方真实图标并按口播锚点融入动画。配乐默认明亮、积极、有活力的无歌词器乐，以低音量铺底、人声优先。混配乐前按语义段检查人声电平，特别关注重说、展示对象或姿势变化与片尾；对照原片平衡局部低录音，再实际听口播混音并检查ducking。整体响度不能代替局部听审；仅要求降低配乐时，只调整BGM及必要的衔接。

详见[共享视觉与质量](skills/rico-short-video/references/mg-visual-standard.md)、[原生MG创作](skills/rico-short-video/references/animation-production.md)、[字幕设计](skills/rico-short-video/references/caption-design.md)、[配乐](skills/rico-short-video/references/audio-style.md)及[案例范围](skills/rico-short-video/references/data/first-native-mg-case.json)。第三方代码来源见[许可说明](docs/THIRD_PARTY_NOTICES.md)。长视频技能尚未被本仓库自动修改。

## 旧工程的模板与预览

公开版包含45项历史官方目录参考、123项已观察到的预览/封面URL及通用制作经验；不包含第三方预览视频、模板原包、账户helper或授权回执。

可以查看[模板链接页](skills/rico-short-video/assets/motiongit/gallery.html)或先启动本机图库服务。可选缓存只在使用者本机，准确SHA匹配时复用：

```text
python3 <技能目录>/scripts/cache_previews.py --list
python3 <技能目录>/scripts/cache_previews.py --kind cover --download
python3 <技能目录>/scripts/cache_previews.py --kind full --download
python3 <技能目录>/scripts/motiongit/serve_gallery.py
```

下载需显式执行，不调用生成服务或读取账户Key；完整预览可能较大。官方URL变化或摘要不符时保留旧缓存并报告。图库启动时校验并优先使用已缓存的预览，下载新缓存后重新启动图库即可。缓存预览不等于获得模板许可。

## 本机资料与配置

默认本机状态目录：`~/.local/share/rico-short-video/`，也可设置`RICO_SHORT_VIDEO_DATA_HOME`。每人维护自己的profile、个人包和校验状态；项目原片、工程和成片留在各任务目录。

仓库没有内部课程目录、私人素材、手机号/邮箱、登录态、模板Key及维护者的“已下载/已授权”状态。课程和会员权益在实际任务中由使用者提供并确认。为Rico制作沿用Rico规范；其他讲述者使用其本人明确要求，不移植Rico的经历或权益。

## 验证与贡献

```text
python3 tools/check_public.py
python3 -m unittest discover -s tests -v
python3 skills/rico-short-video/scripts/test_closeout.py
python3 skills/rico-short-video/scripts/test_material_gate.py
python3 skills/rico-short-video/scripts/test_motion_gate.py
python3 skills/rico-short-video/scripts/test_screen_gate.py
python3 skills/rico-short-video/scripts/test_pacing_gate.py
python3 skills/rico-short-video/scripts/verify_resources.py
node skills/rico-short-video/scripts/test_background_geometry.mjs
```

维护者使用当前skill-creator官方校验工具检查SKILL.md。提交建议时描述问题、适用条件和可公开证据；不要提交个人包、Key、原片或内部资料。发布范围见[PUBLICATION.md](docs/PUBLICATION.md)。

## 许可

当前仓库未指定开源许可证。第三方软件、模板、字体与素材各遵循其自身许可，本仓库不对它们重新授权。
