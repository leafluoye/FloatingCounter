let currentLang = 'zh-CN';

const I18N = {
  'zh-CN': {},
  'en': {}
};

Object.assign(I18N['zh-CN'], {
  appTitle: '桌面悬浮计数器 · 设置',
  globalHkLabel: '全局穿透热键:',
  record: '录制',
  clear: '清空',
  counterListHeader: '计数窗列表',
  addBtn: '+ 新增',
  copyBtn: '复制',
  deleteBtn: '删除',
  tabBasic: '基础与热键',
  tabStyle: '外观样式',
  tabCss: '自定义 CSS',
  tabAuto: '自动计数',
  tabRule: '自定义规则',
  fNameLabel: '窗口名称',
  fShowTitleLabel: '显示标题',
  fCounterIdLabel: '窗口 ID',
  fCopyCounterId: '复制 ID',
  fCounterIdHint: '系统唯一标识（只读），多窗重名时可用 ID 精确联动',
  fValueLabel: '当前计数值',
  fResetValue: '重置为 0',
  fHkIncLabel: '递增 (+1) 热键',
  fHkDecLabel: '递减 (-1) 热键',
  fHkResetLabel: '重置归零热键',
  fHkHoldRepeatLabel: '长按连发',
  fHkHoldRepeatText: '长按递增/递减热键持续增减',
  fHkHoldDelayLabel: '触发延迟',
  fHkHoldIntervalLabel: '连发间隔',
  secUnit: '秒',
  windowFeatureLabel: '窗口特性',
  fTopmostLabel: '始终置顶',
  fClickThroughLabel: '鼠标穿透',
  obsSourceLabel: 'OBS 浏览器源',
  fObsEnabledLabel: '启用本地 OBS 浏览器源',
  fObsPortLabel: '端口',
  fObsUrlLabel: '当前窗口地址',
  fCopyObsUrl: '复制 OBS 链接',
  fObsHint: '在 OBS 中添加「浏览器」源并粘贴此地址即可，支持透明背景与全部自定义 CSS 动效（开关或端口改动需点击「应用并保存」生效）。',
  morandiLabel: '莫兰迪预设',
  customColorLabel: '自定义颜色',
  bgLabel: '背景',
  fgLabel: '文字',
  colorPickBtn: '🎯 吸色',
  fontSizeLabel: '数字大小',
  titleFontSizeLabel: '标题大小',
  opacityLabel: '窗口透明度',
  cssHint: '提示：开启自定义 CSS 后，上述颜色/字号/透明度会作为 CSS 变量注入（--bg-color 等），若自定义 CSS 中写了固定值则会覆盖它们。',
  enableCssLabel: '启用当前计数器自定义 CSS',
  cssPresetDefault: '-- 选择 CSS 模板 --',
  saveTplBtn: '💾 新建/保存模板',
  delTplBtn: '删除模板',
  copyToOthersBtn: '复制到其他计数器',
  aiBannerCssText: '想让 AI 帮你写炫酷样式？复制规范说明文档发给 AI，把生成的 CSS 粘贴到下方即可实时生效。',
  copyAiDocBtn: '📋 复制 AI 说明文档',
  viewDocBtn: '👁 查看文档',
  enableAutoLabel: '启用基础自动计数',
  addPresetAutoRule: '+ 从场景预设添加...',
  presetRapidF: '连按',
  presetLongE: '长按',
  presetSeqQer: '连招序列',
  presetMouse4: '连按鼠标侧键',
  presetTimer60: '每 60 秒定时自动 +1',
  presetLink10: '计数器联动',
  addBlankAutoRule: '+ 添加空白规则',
  enableRuleScriptLabel: '启用当前计数器自定义规则脚本',
  rulePresetDefault: '-- 选择脚本模板 --',
  aiBannerRuleText: '想让 AI 帮你写复杂的自动计数逻辑？复制规范说明文档发给 AI，把生成的 Python 脚本粘贴到下方即可。',
  validateScriptBtn: '校验脚本',
  restoreDefaultBtn: '恢复默认',
  statusReady: '实时预览已就绪',
  cancelCloseBtn: '关闭',
  applySaveBtn: '应用并保存',
  confirmBtn: '确定',
  saveCssTplTitle: '保存自定义 CSS 模板',
  saveCssTplPlaceholder: '输入模板名称，例如：我的暗金风',
  cancelBtn: '取消',
  confirmSaveBtn: '确认保存',
  saveRuleTplTitle: '保存自定义规则脚本模板',
  saveRuleTplPlaceholder: '输入模板名称，例如：我的连招',
  procPickerTitle: '选择当前运行中的进程 / 窗口',
  refreshBtn: '🔄 刷新',
  procSearchPlaceholder: '输入进程名或窗口标题过滤...',
  closeBtn: '关闭',
  copyTargetSelectLabel: '选择接收目标：',
  selectAllBtn: '全选',
  clearBtn: '清空',
  confirmCopyBtn: '确认覆盖',
  adminOk: '管理员权限 ✓',
  adminWarn: '普通权限 ⚠ 点击以管理员重启',
  unnamedCounter: '未命名',
  copySuffix: ' (副本)',
  ruleNamePrefix: '规则 ',
  obsStatusErr: '端口异常',
  obsStatusPending: '待保存生效',
  obsStatusPendingTitle: '请点击右下角「应用并保存」',
  obsStatusOn: '运行中 :',
  obsStatusOff: '未启用',
  copied: '✓ 已复制',
  copyObsUrlBtn: '复制 OBS 链接',
  copyIdBtn: '复制 ID',
  copyAiDocBtnText: '📋 复制 AI 说明文档',
  copyAiDocSuccess: '✓ 已复制！可直接发给 AI',
  statusPreviewing: '实时预览中（未保存）',
  statusSaved: '✓ 已应用并保存',
  statusSaveFailed: '保存失败',
  statusRestored: '✓ 已恢复默认配置',
  statusCopiedObs: '✓ OBS 浏览器源链接已复制: ',
  statusCopiedObsPending: '✓ 链接已复制（请勾选启用并点击「应用并保存」后在 OBS 中加载）',
  statusCopyFailed: '复制失败，请手动选中链接复制',
  statusCopiedId: '✓ 窗口 ID "{0}" 已复制到剪贴板',
  statusCopiedAiCss: '✓ AI CSS 规范文档已复制到剪贴板',
  statusCopiedAiRule: '✓ AI 规则说明文档已复制到剪贴板',
  statusCopyAiFailed: '复制失败，请点击查看文档手动复制',
  statusKeepOne: '至少保留一个计数器窗口！',
  statusObsChanged: 'OBS 设置已修改，请点击「应用并保存」生效',
  statusTplSaved: '✓ 模板 "{0}" 已保存',
  statusTplDeleted: '✓ 模板 "{0}" 已删除',
  statusRuleTplSaved: '✓ 规则模板 "{0}" 已保存',
  statusRuleTplDeleted: '✓ 规则模板 "{0}" 已删除',
  statusCopiedCssToOthers: '✓ 已将当前自定义 CSS 复制到 {0} 个计数器',
  statusCopiedRuleToOthers: '✓ 已将当前规则脚本复制到 {0} 个计数器',
  statusNoOtherCounters: '当前没有其他计数器可复制',
  statusRuleValid: '✓ 语法校验通过',
  statusRuleInvalid: '✗ {0}',
  confirmRestore: '确定要将所有设置恢复为默认配置吗？',
  confirmDelTpl: '确定要删除自定义模板 "{0}" 吗？',
  confirmDelRuleTpl: '确定要删除自定义规则模板 "{0}" 吗？',
  tplNameExists: '⚠️ 名称已存在，确认将覆盖旧模板',
  tplNameNew: '✨ 将保存为新的自定义模板',
  ruleTplNameNew: '✨ 将保存为新的自定义规则模板',
  procScanning: '正在扫描运行中的窗口与进程...',
  procNotFound: '未找到匹配的运行窗口',
  procSelectProc: '选进程',
  procSelectTitle: '选标题',
  copyModalTitleCss: '复制自定义 CSS 到其它计数器',
  copyModalTitleRule: '复制自定义规则脚本到其它计数器',
  copyModalSummaryCss: '来源：{0}（{1}，{2} 字符）',
  copyModalSummaryRule: '来源：{0}（{1}，{2} 字符）',
  enabled: '已启用',
  disabled: '未启用',
  hasCssEnabled: '已有 CSS · 已启用',
  hasCssDisabled: '已有 CSS · 未启用',
  hasRuleEnabled: '已有规则脚本 · 已启用',
  hasRuleDisabled: '已有规则脚本 · 未启用',
  empty: '空',
  confirmOverwriteN: '确认覆盖 ({0})',
  confirmOverwrite: '确认覆盖',
  riskWarning: '⚠️ 其中 {0} 个计数器已有配置，确认后将被覆盖',
  noAutoRules: '暂无自动计数规则，请点击右上方「+ 从场景预设添加」或「+ 添加空白规则」。',
  ruleWhen: '当',
  ruleTypeRapid: '短时连按',
  ruleTypeLong: '长按按键',
  ruleTypeSeq: '按键序列',
  ruleTypeTimer: '定时循环',
  ruleTypeLink: '计数器联动',
  ruleIn: '在',
  ruleSecPress: '秒内按',
  ruleReach: '满',
  ruleTimes: '次',
  ruleHold: '持续按住',
  ruleHoldReach: '达',
  ruleSec: '秒',
  ruleSeqPress: '依次按',
  ruleSeqLimit: '限',
  ruleEvery: '每隔',
  ruleTrigger: '秒触发',
  ruleLinkIncBy: '每累计增加',
  ruleLinkDecBy: '每累计减少',
  ruleLinkGte: '达到 (≥)',
  ruleLinkLte: '低于 (≤)',
  ruleLinkEq: '等于 (=)',
  ruleThen: '→ 则本计数器',
  ruleActInc: '增加 (+)',
  ruleActDec: '减少 (-)',
  ruleActReset: '归零 (0)',
  ruleActSet: '设为 (=)',
  ruleCooldown: '冷却',
  ruleNoRepeat: '秒内不重复',
  ruleTargetWin: '🎯 生效窗口:',
  ruleWinFilterPlaceholder: '留空表示所有窗口生效，或输入/选择进程名或窗口标题',
  ruleSelectProcBtn: '📋 选择运行进程',
  ruleGlobalBtn: '全局',
  ruleNoCounters: '(无可用计数器)',
  ruleAddOtherCounters: '(请先新增其他计数器)',
  btnRecPress: '请按键...',
  btnRecKey: '录键',
  btnRecSeq: '+录键',
  btnMoveUp: '上移',
  btnMoveDown: '下移',
  btnCopyRule: '复制规则',
  btnDelRule: '删除规则',
  optBuiltin: '内置预设',
  optCustom: '我的模板',
  optNoCustom: '(暂无自定义模板)',
  colorPicking: '吸色中...',
  visHideTitle: '点击隐藏',
  visShowTitle: '点击显示',
  colorSwatchTitle: '点击打开滑动拾色器',
  hkRateHint: '(约 {0} 次/秒)',
  cssEditorPlaceholder: '/* 在此粘贴现代 CSS（支持圆角、渐变、发光阴影、@keyframes 动画等）\n   修改后实时同步到桌面悬浮窗 */',
  ruleEditorPlaceholder: '# 在此粘贴 Python 脚本 (必须包含 def on_event(ctx): 函数)\n# 修改后实时校验语法',
  ruleNamePlaceholder: '规则名称',
  copyTitle: '复制',
  deleteTitle: '删除',
  defaultCounterName: '计数器',
  presetRapidFName: '连按 F 拾取/互动计数',
  presetLongEName: '长按 E 键互动计数',
  presetSeqQerName: 'Q → E → R 连招触发',
  presetMouse4Name: '鼠标侧键 Mouse4 连按',
  presetTimer60Name: '每分钟定时 +1',
  presetLink10Name: '源计数器每增加 10 则本计数 +1',
  copyAiRuleDocSuccess: '✓ 已复制！可直接发给 AI',
  statusCopyAiRuleFailed: '复制失败，请点击查看文档手动复制',
  langSwitched: '✓ 已切换为简体中文',
});

Object.assign(I18N['en'], {
  appTitle: 'Floating Counter · Settings',
  globalHkLabel: 'Global Click-Through:',
  record: 'Record',
  clear: 'Clear',
  counterListHeader: 'Counters',
  addBtn: '+ New',
  copyBtn: 'Duplicate',
  deleteBtn: 'Delete',
  tabBasic: 'Basic & Hotkeys',
  tabStyle: 'Appearance',
  tabCss: 'Custom CSS',
  tabAuto: 'Auto Counter',
  tabRule: 'Custom Script',
  fNameLabel: 'Name',
  fShowTitleLabel: 'Show Title',
  fCounterIdLabel: 'Counter ID',
  fCopyCounterId: 'Copy ID',
  fCounterIdHint: 'Unique read-only ID for precise multi-window linking',
  fValueLabel: 'Current Value',
  fResetValue: 'Reset to 0',
  fHkIncLabel: 'Increment (+1) Hotkey',
  fHkDecLabel: 'Decrement (-1) Hotkey',
  fHkResetLabel: 'Reset to 0 Hotkey',
  fHkHoldRepeatLabel: 'Hold to Repeat',
  fHkHoldRepeatText: 'Keep incrementing/decrementing while key is held',
  fHkHoldDelayLabel: 'Initial Delay',
  fHkHoldIntervalLabel: 'Repeat Interval',
  secUnit: 'sec',
  windowFeatureLabel: 'Window Behavior',
  fTopmostLabel: 'Always on Top',
  fClickThroughLabel: 'Click-Through',
  obsSourceLabel: 'OBS Browser Source',
  fObsEnabledLabel: 'Enable Local OBS Browser Source',
  fObsPortLabel: 'Port',
  fObsUrlLabel: 'Widget URL',
  fCopyObsUrl: 'Copy OBS URL',
  fObsHint: 'Add a Browser Source in OBS and paste this URL. Supports transparency & all custom CSS animations (click Apply & Save to apply port/toggle changes).',
  morandiLabel: 'Morandi Presets',
  customColorLabel: 'Custom Colors',
  bgLabel: 'Bg',
  fgLabel: 'Text',
  colorPickBtn: '🎯 Pick',
  fontSizeLabel: 'Number Size',
  titleFontSizeLabel: 'Title Size',
  opacityLabel: 'Opacity',
  cssHint: 'Tip: When Custom CSS is enabled, the color/font-size/opacity above are injected as CSS variables (--bg-color, etc.). Hardcoded values in your CSS will override them.',
  enableCssLabel: 'Enable Custom CSS for this counter',
  cssPresetDefault: '-- Select CSS Template --',
  saveTplBtn: '💾 Save Template',
  delTplBtn: 'Delete Template',
  copyToOthersBtn: 'Copy to Others',
  aiBannerCssText: 'Want AI to design a custom skin? Copy the spec guide for any AI and paste the generated CSS below for live preview.',
  copyAiDocBtn: '📋 Copy AI Guide',
  viewDocBtn: '👁 View Guide',
  enableAutoLabel: 'Enable Basic Auto Counter',
  addPresetAutoRule: '+ Add from Preset...',
  presetRapidF: 'Rapid Tap',
  presetLongE: 'Long Press',
  presetSeqQer: 'Key Combo',
  presetMouse4: 'Mouse Side Button',
  presetTimer60: 'Every 60s Auto +1',
  presetLink10: 'Counter Linking',
  addBlankAutoRule: '+ Add Blank Rule',
  enableRuleScriptLabel: 'Enable Custom Rule Script for this counter',
  rulePresetDefault: '-- Select Script Template --',
  aiBannerRuleText: 'Want AI to write complex counting logic? Copy the script guide for any AI and paste the Python script below.',
  validateScriptBtn: 'Validate Script',
  restoreDefaultBtn: 'Restore Defaults',
  statusReady: 'Live preview ready',
  cancelCloseBtn: 'Close',
  applySaveBtn: 'Apply & Save',
  confirmBtn: 'OK',
  saveCssTplTitle: 'Save Custom CSS Template',
  saveCssTplPlaceholder: 'Template name, e.g. Dark Gold',
  cancelBtn: 'Cancel',
  confirmSaveBtn: 'Save',
  saveRuleTplTitle: 'Save Custom Rule Script Template',
  saveRuleTplPlaceholder: 'Template name, e.g. My Combo',
  procPickerTitle: 'Select Running Process / Window',
  refreshBtn: '🔄 Refresh',
  procSearchPlaceholder: 'Filter by process name or window title...',
  closeBtn: 'Close',
  copyTargetSelectLabel: 'Select target counters:',
  selectAllBtn: 'Select All',
  clearBtn: 'Clear',
  confirmCopyBtn: 'Overwrite Selected',
  adminOk: 'Admin ✓',
  adminWarn: 'Standard User ⚠ Click to Restart as Admin',
  unnamedCounter: 'Untitled',
  copySuffix: ' (Copy)',
  ruleNamePrefix: 'Rule ',
  obsStatusErr: 'Port Error',
  obsStatusPending: 'Pending Save',
  obsStatusPendingTitle: 'Click "Apply & Save" at bottom-right',
  obsStatusOn: 'Running :',
  obsStatusOff: 'Disabled',
  copied: '✓ Copied',
  copyObsUrlBtn: 'Copy OBS URL',
  copyIdBtn: 'Copy ID',
  copyAiDocBtnText: '📋 Copy AI Guide',
  copyAiDocSuccess: '✓ Copied! Paste to AI',
  statusPreviewing: 'Live preview (unsaved)',
  statusSaved: '✓ Applied & saved',
  statusSaveFailed: 'Save failed',
  statusRestored: '✓ Defaults restored',
  statusCopiedObs: '✓ OBS Browser Source URL copied: ',
  statusCopiedObsPending: '✓ URL copied (enable OBS and click Apply & Save before loading in OBS)',
  statusCopyFailed: 'Copy failed, please copy manually',
  statusCopiedId: '✓ Counter ID "{0}" copied to clipboard',
  statusCopiedAiCss: '✓ AI CSS guide copied to clipboard',
  statusCopiedAiRule: '✓ AI Rule script guide copied to clipboard',
  statusCopyAiFailed: 'Copy failed, please open View Guide to copy manually',
  statusKeepOne: 'At least one counter window must remain!',
  statusObsChanged: 'OBS settings changed, click "Apply & Save" to take effect',
  statusTplSaved: '✓ Template "{0}" saved',
  statusTplDeleted: '✓ Template "{0}" deleted',
  statusRuleTplSaved: '✓ Rule template "{0}" saved',
  statusRuleTplDeleted: '✓ Rule template "{0}" deleted',
  statusCopiedCssToOthers: '✓ Copied Custom CSS to {0} counter(s)',
  statusCopiedRuleToOthers: '✓ Copied rule script to {0} counter(s)',
  statusNoOtherCounters: 'No other counters to copy to',
  statusRuleValid: '✓ Syntax validation passed',
  statusRuleInvalid: '✗ {0}',
  confirmRestore: 'Restore all settings to factory defaults?',
  confirmDelTpl: 'Delete custom template "{0}"?',
  confirmDelRuleTpl: 'Delete custom rule template "{0}"?',
});
Object.assign(I18N['en'], {
  tplNameExists: '⚠️ Name exists, will overwrite existing template',
  tplNameNew: '✨ Will save as a new custom template',
  ruleTplNameNew: '✨ Will save as a new custom rule template',
  procScanning: 'Scanning running windows & processes...',
  procNotFound: 'No matching running window found',
  procSelectProc: 'Process',
  procSelectTitle: 'Title',
  copyModalTitleCss: 'Copy Custom CSS to Other Counters',
  copyModalTitleRule: 'Copy Custom Rule Script to Other Counters',
  copyModalSummaryCss: 'Source: {0} ({1}, {2} chars)',
  copyModalSummaryRule: 'Source: {0} ({1}, {2} chars)',
  enabled: 'Enabled',
  disabled: 'Disabled',
  hasCssEnabled: 'Has CSS · Enabled',
  hasCssDisabled: 'Has CSS · Disabled',
  hasRuleEnabled: 'Has Script · Enabled',
  hasRuleDisabled: 'Has Script · Disabled',
  empty: 'Empty',
  confirmOverwriteN: 'Overwrite ({0})',
  confirmOverwrite: 'Overwrite Selected',
  riskWarning: '⚠️ {0} counter(s) already have config and will be overwritten',
  noAutoRules: 'No auto counter rules yet. Click "+ Add from Preset..." or "+ Add Blank Rule" above.',
  ruleWhen: 'When',
  ruleTypeRapid: 'Rapid Tap',
  ruleTypeLong: 'Long Press',
  ruleTypeSeq: 'Key Sequence',
  ruleTypeTimer: 'Interval Timer',
  ruleTypeLink: 'Counter Link',
  ruleIn: 'within',
  ruleSecPress: 's press',
  ruleReach: 'for',
  ruleTimes: 'times',
  ruleHold: 'hold',
  ruleHoldReach: 'for',
  ruleSec: 's',
  ruleSeqPress: 'press sequence',
  ruleSeqLimit: 'within',
  ruleEvery: 'every',
  ruleTrigger: 's trigger',
  ruleLinkIncBy: 'increases by',
  ruleLinkDecBy: 'decreases by',
  ruleLinkGte: 'reaches (≥)',
  ruleLinkLte: 'drops to (≤)',
  ruleLinkEq: 'equals (=)',
  ruleThen: '→ then this counter',
  ruleActInc: 'Add (+)',
  ruleActDec: 'Subtract (-)',
  ruleActReset: 'Reset (0)',
  ruleActSet: 'Set (=)',
  ruleCooldown: 'Cooldown',
  ruleNoRepeat: 's no repeat',
  ruleTargetWin: '🎯 Target Window:',
  ruleWinFilterPlaceholder: 'Leave blank for all windows, or enter/pick process or title',
  ruleSelectProcBtn: '📋 Pick Process',
  ruleGlobalBtn: 'Global',
  ruleNoCounters: '(No counters available)',
  ruleAddOtherCounters: '(Add another counter first)',
  btnRecPress: 'Press key...',
  btnRecKey: 'Rec',
  btnRecSeq: '+Rec',
  btnMoveUp: 'Up',
  btnMoveDown: 'Down',
  btnCopyRule: 'Duplicate',
  btnDelRule: 'Delete',
  optBuiltin: 'Built-in Presets',
  optCustom: 'My Templates',
  optNoCustom: '(No custom templates)',
  colorPicking: 'Picking...',
  visHideTitle: 'Click to Hide',
  visShowTitle: 'Click to Show',
  hkRateHint: '(~{0} / sec)',
  colorSwatchTitle: 'Click to open HSV color picker',
  cssEditorPlaceholder: '/* Paste modern CSS here (rounded corners, gradients, glow shadows, @keyframes, etc.)\n   Changes preview in real-time on the floating counter */',
  ruleEditorPlaceholder: '# Paste Python script here (must define def on_event(ctx):)\n# Syntax is validated in real-time',
  ruleNamePlaceholder: 'Rule name',
  copyTitle: 'Duplicate',
  deleteTitle: 'Delete',
  defaultCounterName: 'Counter',
  presetRapidFName: 'Rapid Tap F to Loot/Interact',
  presetLongEName: 'Hold E to Interact',
  presetSeqQerName: 'Q → E → R Skill Combo',
  presetMouse4Name: 'Rapid Tap Mouse4 (Side Button)',
  presetTimer60Name: 'Timer: Every Minute +1',
  presetLink10Name: 'Source Counter increases by 10 -> +1',
  copyAiRuleDocSuccess: '✓ Copied! Paste to AI',
  statusCopyAiRuleFailed: 'Copy failed, please open View Guide to copy manually',
  langSwitched: '✓ Switched to English',
});
const PRESET_LABEL_EN = {
  '雾霭灰蓝': 'Misty Slate',
  '鼠尾草绿': 'Sage Green',
  '暖陶燕麦': 'Warm Oat',
  '烟粉暮紫': 'Dusty Plum',
  '海盐浅灰': 'Sea Salt',
  '极简磨砂': 'Minimal Frost',
  '赛博霓虹': 'Cyber Neon',
  '悬浮胶囊': 'Floating Pill',
  '复古像素': 'Retro Pixel',
  '漫画': 'Comic Pop',
  '惊爆价': 'Burst Sale',
  '倒计时': 'Countdown Timer',
};

function t(key, ...args) {
  const dict = I18N[currentLang] || I18N['zh-CN'];
  let str = dict[key] !== undefined ? dict[key] : (I18N['zh-CN'][key] !== undefined ? I18N['zh-CN'][key] : key);
  args.forEach((arg, idx) => {
    str = str.replace(new RegExp('\\{' + idx + '\\}', 'g'), String(arg));
  });
  return str;
}

function displayPresetName(name) {
  if (currentLang === 'en' && PRESET_LABEL_EN[name]) {
    return PRESET_LABEL_EN[name];
  }
  return name;
}

function applyLanguage(lang, skipDynamicRender = false) {
  currentLang = (lang && String(lang).toLowerCase().startsWith('zh')) ? 'zh-CN' : 'en';
  state.language = currentLang;
  document.documentElement.lang = currentLang;
  document.title = t('appTitle');

  document.querySelectorAll('[data-i18n]').forEach(el => {
    const key = el.getAttribute('data-i18n');
    if (key) el.innerText = t(key);
  });
  document.querySelectorAll('[data-i18n-placeholder]').forEach(el => {
    const key = el.getAttribute('data-i18n-placeholder');
    if (key) el.placeholder = t(key);
  });

  const cssEditor = document.getElementById('fCustomCss');
  if (cssEditor) cssEditor.placeholder = t('cssEditorPlaceholder');
  const ruleEditor = document.getElementById('fRuleScript');
  if (ruleEditor) ruleEditor.placeholder = t('ruleEditorPlaceholder');
  const swBg = document.getElementById('swatchBg');
  if (swBg) swBg.title = t('colorSwatchTitle');
  const swFg = document.getElementById('swatchFg');
  if (swFg) swFg.title = t('colorSwatchTitle');

  const btnLang = document.getElementById('btnLangToggle');
  if (btnLang) {
    btnLang.innerText = currentLang === 'zh-CN' ? '🌐 中文 / EN' : '🌐 EN / 中文';
  }

  if (!skipDynamicRender) {
    renderHeader();
    renderPresets();
    renderRulePresets();
    renderSidebar();
    renderObsSection();
    updateHkHoldRateHint();
    updatePickerButtons();
    resetRecButtons();
    const cur = state.counters[state.currentIndex];
    if (cur) {
      cur.auto_rules = collectAutoRules();
      renderAutoRules(cur.auto_rules || []);
    }
    validateRuleScript();
  }
}

async function toggleLanguage() {
  const nextLang = currentLang === 'zh-CN' ? 'en' : 'zh-CN';
  if (window.pywebview && window.pywebview.api && window.pywebview.api.toggle_language) {
    await window.pywebview.api.toggle_language(nextLang);
  } else {
    applyLanguage(nextLang);
    setStatus(t('langSwitched'));
  }
}

window.onLanguageUpdated = function(newLang, aiDoc, aiRuleDoc) {
  if (typeof aiDoc === 'string') {
    state.aiDoc = aiDoc;
    const d1 = document.getElementById('docDrawer');
    if (d1) d1.innerText = aiDoc;
  }
  if (typeof aiRuleDoc === 'string') {
    state.aiRuleDoc = aiRuleDoc;
    const d2 = document.getElementById('ruleDocDrawer');
    if (d2) d2.innerText = aiRuleDoc;
  }
  applyLanguage(newLang);
  setStatus(t('langSwitched'));
};


let state = {
    global_toggle_click_through: '',
    strict_single_key_hotkeys: true,
    obs_server_enabled: false,
    obs_server_port: 18765,
    obs_status: { running: false, port: 18765, error: '' },
    counters: [],
    currentIndex: 0,
    isAdmin: false,
    morandiPresets: {},
    cssPresets: {},
    customCssTemplates: {},
    aiDoc: '',
    rulePresets: {},
    customRuleTemplates: {},
    aiRuleDoc: ''
  };
  let cssTimer = null;
  let ruleScriptTimer = null;
  let previewTimer = null;
  let recordingTarget = null;
  let pickingTarget = null; // 'bg' or 'fg'

  // HSV Picker State
  let hsvState = {
    h: 0, s: 1, v: 1,
    target: 'bg', // 'bg' or 'fg'
    isOpen: false
  };

  window.addEventListener('pywebviewready', async () => {
    const data = await window.pywebview.api.get_initial_state();
    state.global_toggle_click_through = data.config.global_toggle_click_through || '';
    state.strict_single_key_hotkeys = data.config.strict_single_key_hotkeys !== false;
    state.obs_server_enabled = !!data.config.obs_server_enabled;
    state.obs_server_port = data.config.obs_server_port || 18765;
    state.obs_status = data.obs_status || { running: false, port: state.obs_server_port, error: '' };
    state.counters = data.config.counters || [];
    state.customCssTemplates = data.config.custom_css_templates || {};
    state.customRuleTemplates = data.config.custom_rule_templates || {};
    state.currentIndex = 0;
    state.isAdmin = data.is_admin;
    state.morandiPresets = data.morandi_presets || {};
    state.cssPresets = data.css_presets || {};
    state.aiDoc = data.ai_doc || '';
    state.rulePresets = data.rule_presets || {};
    state.aiRuleDoc = data.ai_rule_doc || '';

    applyLanguage(data.config && data.config.language ? data.config.language : 'zh-CN', true);
    initHsvPicker();
    renderHeader();
    renderPresets();
    renderRulePresets();
    renderSidebar();
    loadCurrentForm();

    document.getElementById('docDrawer').innerText = state.aiDoc;
    document.getElementById('ruleDocDrawer').innerText = state.aiRuleDoc;
  });

  function renderHeader() {
    document.getElementById('globalToggleHk').value = state.global_toggle_click_through;
    const badge = document.getElementById('adminBadge');
    if (state.isAdmin) {
      badge.innerHTML = `<span class="badge badge-ok">${escapeHtmlAttr(t('adminOk'))}</span>`;
    } else {
      badge.innerHTML = `<button class="badge badge-warn" onclick="relaunchAdmin()">${escapeHtmlAttr(t('adminWarn'))}</button>`;
    }
  }

  function renderPresets() {
    const mBox = document.getElementById('presetThemesBox');
    mBox.innerHTML = '';
    for (const [name, c] of Object.entries(state.morandiPresets)) {
      const btn = document.createElement('button');
      btn.className = 'btn';
      btn.innerText = displayPresetName(name);
      btn.onclick = () => {
        updateColor('bg', c.bg);
        updateColor('fg', c.fg);
        onFieldChange();
      };
      mBox.appendChild(btn);
    }

    const sel = document.getElementById('cssPresetSelect');

    sel.innerHTML = `<option value="">${escapeHtmlAttr(t('cssPresetDefault'))}</option>`;
    
    const gBuiltin = document.createElement('optgroup');
    gBuiltin.label = t('optBuiltin');
    for (const name of Object.keys(state.cssPresets)) {
      const opt = document.createElement('option');
      opt.value = 'builtin:' + name;
      opt.innerText = displayPresetName(name);
      gBuiltin.appendChild(opt);
    }
    sel.appendChild(gBuiltin);

    const gCustom = document.createElement('optgroup');
    gCustom.label = t('optCustom');
    gCustom.id = 'customTemplateGroup';
    renderCustomTemplateOptions(gCustom);
    sel.appendChild(gCustom);

    updateTemplateSelectValue();
    return;
  }

  function renderCustomTemplateOptions(group) {
    group.innerHTML = '';
    const names = Object.keys(state.customCssTemplates).sort();
    if (names.length === 0) {
      const opt = document.createElement('option');
      opt.disabled = true;
      opt.innerText = t('optNoCustom');
      group.appendChild(opt);
    } else {
      for (const name of names) {
        const opt = document.createElement('option');
        opt.value = 'custom:' + name;
        opt.innerText = name;
        group.appendChild(opt);
      }
    }
  }

  function updateTemplateSelectValue() {
    const c = state.counters[state.currentIndex];
    const sel = document.getElementById('cssPresetSelect');
    const delBtn = document.getElementById('btnDeleteTemplate');
    if (c && c.css_template_name) {
      sel.value = c.css_template_name;
      delBtn.disabled = !c.css_template_name.startsWith('custom:');
    } else {
      sel.value = '';
      delBtn.disabled = true;
    }
  }

  function cancelActiveTools() {
    if (recordingTarget) {
      if (window.pywebview && window.pywebview.api) {
        window.pywebview.api.cancel_record_hotkey();
      }
      recordingTarget = null;
      resetRecButtons();
    }
    if (pickingTarget) {
      if (window.pywebview && window.pywebview.api) {
        window.pywebview.api.cancel_color_picker();
      }
      pickingTarget = null;
      updatePickerButtons();
    }
    if (hsvState.isOpen) {
      closeColorPicker();
    }
  }

  function renderSidebar() {
    const list = document.getElementById('counterList');
    list.innerHTML = '';
    state.counters.forEach((c, idx) => {
      const row = document.createElement('div');
      row.className = 'counter-item' + (idx === state.currentIndex ? ' active' : '');
      row.onclick = () => {
        if (idx === state.currentIndex) return;
        cancelActiveTools();
        saveFormToModel();
        state.currentIndex = idx;
        renderSidebar();
        loadCurrentForm();
      };

      const left = document.createElement('div');
      left.className = 'counter-item-left';
      const nameSpan = document.createElement('span');
      nameSpan.className = 'counter-name';
      nameSpan.innerText = c.name || t('unnamedCounter');
      const valSpan = document.createElement('span');
      valSpan.className = 'counter-val-pill';
      valSpan.innerText = c.value;
      left.appendChild(nameSpan);
      left.appendChild(valSpan);

      const visBtn = document.createElement('button');
      visBtn.className = 'vis-btn';
      visBtn.title = c.visible ? t('visHideTitle') : t('visShowTitle');
      visBtn.innerText = c.visible ? '👁' : '🚫';
      visBtn.onclick = (e) => {
        e.stopPropagation();
        c.visible = !c.visible;
        renderSidebar();
        triggerPreview();
      };

      row.appendChild(left);
      row.appendChild(visBtn);
      list.appendChild(row);
    });
  }

  function loadCurrentForm() {
    const c = state.counters[state.currentIndex];
    if (!c) return;
    document.getElementById('fName').value = c.name || '';
    const idEl = document.getElementById('fCounterId');
    if (idEl) idEl.innerText = c.id || '';
    document.getElementById('fShowTitle').checked = !!c.show_title;
    document.getElementById('fValue').value = c.value ?? 0;
    document.getElementById('fHkInc').value = c.hotkey_inc || '';
    document.getElementById('fHkDec').value = c.hotkey_dec || '';
    document.getElementById('fHkReset').value = c.hotkey_reset || '';
    document.getElementById('fHkHoldRepeat').checked = !!c.hotkey_hold_repeat;
    document.getElementById('fHkHoldDelay').value = c.hotkey_hold_delay ?? 0.4;
    document.getElementById('fHkHoldInterval').value = c.hotkey_hold_interval ?? 0.1;
    toggleHkHoldRepeatUI();
    updateHkHoldRateHint();
    document.getElementById('fTopmost').checked = !!c.always_on_top;
    document.getElementById('fClickThrough').checked = !!c.click_through;
    
    updateColor('bg', c.bg_color || '#2B3238', false);
    updateColor('fg', c.fg_color || '#C9D4DC', false);

    document.getElementById('fFontSize').value = c.font_size || 36;
    document.getElementById('lblFontSize').innerText = (c.font_size || 36) + ' px';
    document.getElementById('fTitleFontSize').value = c.title_font_size || 12;
    document.getElementById('lblTitleFontSize').innerText = (c.title_font_size || 12) + ' px';

    document.getElementById('fOpacity').value = c.opacity ?? 0.9;
    document.getElementById('lblOpacity').innerText = Math.round((c.opacity ?? 0.9) * 100) + '%';
    document.getElementById('fEnableCss').checked = !!c.enable_custom_css;
    document.getElementById('fCustomCss').value = c.custom_css || '';
    
    updateTemplateSelectValue();
    
    // Auto Counter
    document.getElementById('fEnableAuto').checked = !!c.enable_auto_count;
    renderAutoRules(c.auto_rules || []);
    
    // Rule Script
    document.getElementById('fEnableRuleScript').checked = !!c.enable_custom_rule_script;
    document.getElementById('fRuleScript').value = c.custom_rule_script || '';
    updateRuleTemplateSelectValue();
    validateRuleScript();
    renderObsSection();
  }

  function saveFormToModel() {
    state.global_toggle_click_through = document.getElementById('globalToggleHk').value.trim();
    const obsEnEl = document.getElementById('fObsEnabled');
    const obsPortEl = document.getElementById('fObsPort');
    if (obsEnEl) state.obs_server_enabled = !!obsEnEl.checked;
    if (obsPortEl) {
      const raw = obsPortEl.value.trim();
      state.obs_server_port = /^-?\d+$/.test(raw) ? parseInt(raw, 10) : raw;
    }
    const c = state.counters[state.currentIndex];
    if (!c) return;
    c.name = document.getElementById('fName').value.trim() || t('defaultCounterName');
    c.show_title = document.getElementById('fShowTitle').checked;
    const v = parseInt(document.getElementById('fValue').value, 10);
    if (!isNaN(v)) c.value = v;
    c.hotkey_inc = document.getElementById('fHkInc').value.trim();
    c.hotkey_dec = document.getElementById('fHkDec').value.trim();
    c.hotkey_reset = document.getElementById('fHkReset').value.trim();
    c.hotkey_hold_repeat = document.getElementById('fHkHoldRepeat').checked;
    const holdDelay = parseFloat(document.getElementById('fHkHoldDelay').value);
    c.hotkey_hold_delay = isNaN(holdDelay) ? 0.4 : Math.max(0.1, Math.min(3.0, holdDelay));
    const holdInterval = parseFloat(document.getElementById('fHkHoldInterval').value);
    c.hotkey_hold_interval = isNaN(holdInterval) ? 0.1 : Math.max(0.03, Math.min(2.0, holdInterval));
    c.always_on_top = document.getElementById('fTopmost').checked;
    c.click_through = document.getElementById('fClickThrough').checked;
    c.bg_color = document.getElementById('fBgColor').value;
    c.fg_color = document.getElementById('fFgColor').value;
    c.font_size = parseInt(document.getElementById('fFontSize').value, 10);
    c.title_font_size = parseInt(document.getElementById('fTitleFontSize').value, 10);
    c.opacity = parseFloat(document.getElementById('fOpacity').value);
    c.enable_custom_css = document.getElementById('fEnableCss').checked;
    c.custom_css = document.getElementById('fCustomCss').value;
    
    c.enable_auto_count = document.getElementById('fEnableAuto').checked;
    c.auto_rules = collectAutoRules();
    
    c.enable_custom_rule_script = document.getElementById('fEnableRuleScript').checked;
    c.custom_rule_script = document.getElementById('fRuleScript').value;
    c.css_template_name = document.getElementById('cssPresetSelect').value;
    c.rule_script_template_name = document.getElementById('rulePresetSelect').value;
  }

  function switchTab(name, btn) {
    closeColorPicker();
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.tab-pane').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById('tab-' + name).classList.add('active');
  }

  function schedulePreview() {
    clearTimeout(previewTimer);
    previewTimer = setTimeout(() => {
      triggerPreview();
    }, 180);
  }

  function onFieldChange(useDebounce = false) {
    saveFormToModel();
    renderSidebar();
    if (useDebounce) {
      schedulePreview();
    } else {
      triggerPreview();
    }
  }

  function updateColor(type, hex, trigger = true) {
    const hexInp = document.getElementById('hex' + (type === 'bg' ? 'Bg' : 'Fg'));
    const swatch = document.getElementById('swatch' + (type === 'bg' ? 'Bg' : 'Fg'));
    const hidden = document.getElementById('f' + (type === 'bg' ? 'BgColor' : 'FgColor'));
    
    hex = hex.toUpperCase();
    if (!hex.startsWith('#')) hex = '#' + hex;
    
    hexInp.value = hex;
    swatch.style.backgroundColor = hex;
    hidden.value = hex;
    
    if (trigger) onFieldChange();
  }

  function onHexInput(type, val) {
    if (/^#?[0-9A-F]{0,6}$/i.test(val)) {
      if (val.length >= 4) {
        let hex = val.startsWith('#') ? val : '#' + val;
        if (hex.length === 4 || hex.length === 7) {
          updateColor(type, hex);
        }
      }
    }
  }

  function normalizeHexInput(type) {
    const inp = document.getElementById('hex' + (type === 'bg' ? 'Bg' : 'Fg'));
    let val = inp.value.trim();
    if (!val.startsWith('#')) val = '#' + val;
    if (!/^#[0-9A-F]{6}$/i.test(val)) {
      const c = state.counters[state.currentIndex];
      val = (type === 'bg' ? c.bg_color : c.fg_color) || (type === 'bg' ? '#2B3238' : '#C9D4DC');
    }
    updateColor(type, val);
  }

  function onFontSlider() {
    const val = document.getElementById('fFontSize').value;
    document.getElementById('lblFontSize').innerText = val + ' px';
    onFieldChange();
  }

  function stepFont(delta) {
    const el = document.getElementById('fFontSize');
    const next = Math.min(96, Math.max(14, parseInt(el.value, 10) + delta));
    el.value = next;
    onFontSlider();
  }

  function onTitleFontSlider() {
    const val = document.getElementById('fTitleFontSize').value;
    document.getElementById('lblTitleFontSize').innerText = val + ' px';
    onFieldChange();
  }

  function stepTitleFont(delta) {
    const el = document.getElementById('fTitleFontSize');
    const next = Math.min(48, Math.max(8, parseInt(el.value, 10) + delta));
    el.value = next;
    onTitleFontSlider();
  }

  function onOpacitySlider() {
    const val = parseFloat(document.getElementById('fOpacity').value);
    document.getElementById('lblOpacity').innerText = Math.round(val * 100) + '%';
    onFieldChange();
  }

  function resetCurrentVal() {
    document.getElementById('fValue').value = 0;
    onFieldChange();
  }

  function toggleHkHoldRepeatUI() {
    const checked = document.getElementById('fHkHoldRepeat').checked;
    const row = document.getElementById('hkHoldRepeatConfigRow');
    if (row) row.style.display = checked ? 'flex' : 'none';
  }

  function updateHkHoldRateHint() {
    const intervalEl = document.getElementById('fHkHoldInterval');
    const lbl = document.getElementById('lblHkHoldRate');
    if (!intervalEl || !lbl) return;
    const val = parseFloat(intervalEl.value);
    if (!isNaN(val) && val > 0) {
      const rate = Math.round(10 / val) / 10;
      lbl.innerText = t('hkRateHint', rate);
    } else {
      lbl.innerText = '';
    }
  }

  function getCurrentObsUrl() {
    const c = state.counters[state.currentIndex];
    const cid = c && c.id ? c.id : '';
    const p = parseInt(state.obs_server_port, 10);
    const port = (!isNaN(p) && p >= 1024 && p <= 65535) ? p : 18765;
    if (!cid) return '';
    return 'http://127.0.0.1:' + port + '/counter/' + encodeURIComponent(cid);
  }

  function renderObsSection() {
    const enEl = document.getElementById('fObsEnabled');
    const portEl = document.getElementById('fObsPort');
    const urlEl = document.getElementById('fObsUrl');
    const badgeEl = document.getElementById('obsStatusBadge');
    if (enEl && enEl.checked !== !!state.obs_server_enabled) {
      enEl.checked = !!state.obs_server_enabled;
    }
    if (portEl && document.activeElement !== portEl) {
      portEl.value = state.obs_server_port ?? 18765;
    }
    if (urlEl) {
      urlEl.value = getCurrentObsUrl();
    }
    if (badgeEl) {
      const st = state.obs_status || {};
      const desiredEn = !!state.obs_server_enabled;
      const desiredPort = parseInt(state.obs_server_port, 10);
      if (st.error) {
        badgeEl.className = 'obs-status-badge obs-status-err';
        badgeEl.innerText = t('obsStatusErr');
        badgeEl.title = st.error;
      } else if (desiredEn !== !!st.running || (desiredEn && desiredPort !== parseInt(st.port, 10))) {
        badgeEl.className = 'obs-status-badge obs-status-pending';
        badgeEl.innerText = t('obsStatusPending');
        badgeEl.title = t('obsStatusPendingTitle');
      } else if (st.running) {
        badgeEl.className = 'obs-status-badge obs-status-on';
        badgeEl.innerText = t('obsStatusOn') + st.port;
        badgeEl.title = '';
      } else {
        badgeEl.className = 'obs-status-badge obs-status-off';
        badgeEl.innerText = t('obsStatusOff');
        badgeEl.title = '';
      }
    }
  }

  function onObsFieldChange() {
    const enEl = document.getElementById('fObsEnabled');
    const portEl = document.getElementById('fObsPort');
    if (enEl) state.obs_server_enabled = !!enEl.checked;
    if (portEl) {
      const raw = portEl.value.trim();
      state.obs_server_port = /^-?\d+$/.test(raw) ? parseInt(raw, 10) : raw;
    }
    if (state.obs_status && state.obs_status.error) {
      state.obs_status = {
        running: !!state.obs_status.running,
        port: state.obs_status.port || 18765,
        error: ''
      };
    }
    renderObsSection();
    setStatus(t('statusObsChanged'));
  }

  async function copyObsUrl() {
    const url = getCurrentObsUrl();
    if (!url || !window.pywebview || !window.pywebview.api) return;
    const ok = await window.pywebview.api.copy_text(url);
    const btn = document.getElementById('btnCopyObsUrl');
    if (ok) {
      if (btn) {
        btn.innerText = t('copied');
        setTimeout(() => { btn.innerText = t('copyObsUrlBtn'); }, 1600);
      }
      const st = state.obs_status || {};
      if (st.running && parseInt(st.port, 10) === parseInt(state.obs_server_port, 10)) {
        setStatus(t('statusCopiedObs') + url);
      } else {
        setStatus(t('statusCopiedObsPending'));
      }
    } else {
      setStatus(t('statusCopyFailed'), true);
    }
  }

  async function copyCurrentCounterId() {
    const c = state.counters[state.currentIndex];
    const cid = c && c.id ? c.id : '';
    if (!cid || !window.pywebview || !window.pywebview.api) return;
    const ok = await window.pywebview.api.copy_text(cid);
    const btn = document.getElementById('btnCopyCounterId');
    if (ok) {
      if (btn) {
        btn.innerText = t('copied');
        setTimeout(() => { btn.innerText = t('copyIdBtn'); }, 1600);
      }
      setStatus(t('statusCopiedId', cid));
    } else {
      setStatus(t('statusCopyFailed'), true);
    }
  }

  function onCssInput() {
    clearTimeout(cssTimer);
    cssTimer = setTimeout(() => {
      saveFormToModel();
      triggerPreview();
    }, 180);
  }

  function triggerPreview() {
    clearTimeout(previewTimer);
    if (window.pywebview && window.pywebview.api) {
      window.pywebview.api.live_preview({
        language: state.language,
        global_toggle_click_through: state.global_toggle_click_through,
        strict_single_key_hotkeys: state.strict_single_key_hotkeys,
        obs_server_enabled: state.obs_server_enabled,
        obs_server_port: parseInt(state.obs_server_port, 10) || 18765,
        counters: state.counters,
        custom_css_templates: state.customCssTemplates,
        custom_rule_templates: state.customRuleTemplates
      });
      setStatus(t('statusPreviewing'));
    }
  }

  document.getElementById('fCustomCss').addEventListener('keydown', function(e) {
    if (e.key === 'Tab') {
      e.preventDefault();
      const start = this.selectionStart;
      const end = this.selectionEnd;
      this.value = this.value.substring(0, start) + '  ' + this.value.substring(end);
      this.selectionStart = this.selectionEnd = start + 2;
      onCssInput();
    }
  });

  function applyCssPreset(val) {
    if (!val) return;
    let css = '';
    if (val.startsWith('builtin:')) {
      css = state.cssPresets[val.substring(8)];
    } else if (val.startsWith('custom:')) {
      css = state.customCssTemplates[val.substring(7)];
    }
    if (css) {
      document.getElementById('fEnableCss').checked = true;
      document.getElementById('fCustomCss').value = css;
      onFieldChange();
    }
  }

  function clearCustomCss() {
    document.getElementById('fCustomCss').value = '';
    document.getElementById('fEnableCss').checked = false;
    document.getElementById('cssPresetSelect').value = '';
    onFieldChange();
  }

  function copyCssToOthers() {
    openCopyTargetModal('css');
  }

  async function copyAiDoc() {
    const ok = await window.pywebview.api.copy_ai_doc();
    const btn = document.getElementById('btnCopyAiDoc');
    if (ok) {
      btn.innerText = t('copyAiDocSuccess');
      setStatus(t('statusCopiedAiCss'));
      setTimeout(() => { btn.innerText = t('copyAiDocBtnText'); }, 2200);
    } else {
      setStatus(t('statusCopyAiFailed'), true);
    }
  }

  function toggleDocDrawer() {
    document.getElementById('docDrawer').classList.toggle('open');
  }

  function addCounter() {
    cancelActiveTools();
    saveFormToModel();
    state.counters.push({
      id: 'c_' + Math.random().toString(16).slice(2, 10),
      name: t('defaultCounterName') + ' ' + (state.counters.length + 1),
      value: 0,
      show_title: true,
      hotkey_inc: '',
      hotkey_dec: '',
      hotkey_reset: '',
      always_on_top: true,
      click_through: false,
      opacity: 0.9,
      bg_color: '#2B3238',
      fg_color: '#C9D4DC',
      font_size: 36,
      title_font_size: 12,
      visible: true,
      enable_custom_css: false,
      custom_css: '',
      css_template_name: '',
      enable_auto_count: false,
      auto_rules: [],
      enable_custom_rule_script: false,
      custom_rule_script: '',
      rule_script_template_name: '',
      hotkey_hold_repeat: false,
      hotkey_hold_delay: 0.4,
      hotkey_hold_interval: 0.1
    });
    state.currentIndex = state.counters.length - 1;
    renderSidebar();
    loadCurrentForm();
    triggerPreview();
  }

  function copyCounter() {
    cancelActiveTools();
    saveFormToModel();
    const src = state.counters[state.currentIndex];
    if (!src) return;
    const dup = JSON.parse(JSON.stringify(src));
    dup.id = 'c_' + Math.random().toString(16).slice(2, 10);
    dup.name = src.name + t('copySuffix');
    dup.hotkey_inc = '';
    dup.hotkey_dec = '';
    dup.hotkey_reset = '';
    dup.x = null;
    dup.y = null;
    state.counters.push(dup);
    state.currentIndex = state.counters.length - 1;
    renderSidebar();
    loadCurrentForm();
    triggerPreview();
  }

  function deleteCounter() {
    if (state.counters.length <= 1) {
      setStatus(t('statusKeepOne'), true);
      return;
    }
    cancelActiveTools();
    state.counters.splice(state.currentIndex, 1);
    state.currentIndex = Math.max(0, state.currentIndex - 1);
    renderSidebar();
    loadCurrentForm();
    triggerPreview();
  }

  // Hotkey Recording
  function getHkTargetInfo(target) {
    if (target === 'global') return { inputId: 'globalToggleHk', btnId: 'btnRecGlobal' };
    if (target === 'inc') return { inputId: 'fHkInc', btnId: 'btnRecInc' };
    if (target === 'dec') return { inputId: 'fHkDec', btnId: 'btnRecDec' };
    if (target === 'reset') return { inputId: 'fHkReset', btnId: 'btnRecReset' };
    if (target && target.startsWith('rule_key_')) {
      const idx = target.substring(9);
      return { inputId: 'ruleTargetKey_' + idx, btnId: 'btnRecRuleKey_' + idx, isRuleKey: true, ruleIndex: parseInt(idx, 10) };
    }
    if (target && target.startsWith('rule_seq_')) {
      const idx = target.substring(9);
      return { inputId: 'ruleSeqInput_' + idx, btnId: 'btnRecRuleSeq_' + idx, isRuleSeq: true, ruleIndex: parseInt(idx, 10) };
    }
    return null;
  }

  function resetRecButtons() {
    ['global', 'inc', 'dec', 'reset'].forEach(key => {
      const info = getHkTargetInfo(key);
      const btn = document.getElementById(info.btnId);
      if (btn) {
        btn.innerText = t('record');
        btn.classList.remove('btn-recording');
      }
    });
    document.querySelectorAll('.rule-rec-btn').forEach(btn => {
      const lkey = btn.dataset.labelKey;
      btn.innerText = lkey ? t(lkey) : (btn.dataset.defaultLabel || t('record'));
      btn.classList.remove('btn-recording');
    });
  }

  async function startRecord(target) {
    if (recordingTarget === target) {
      await window.pywebview.api.cancel_record_hotkey();
      recordingTarget = null;
      resetRecButtons();
      return;
    }
    resetRecButtons();
    recordingTarget = target;
    const info = getHkTargetInfo(target);
    if (!info) return;
    const btn = document.getElementById(info.btnId);
    if (btn) {
      btn.innerText = t('btnRecPress');
      btn.classList.add('btn-recording');
    }
    if (info && info.isRuleKey) {
      const btnLong = document.getElementById('btnRecRuleKeyLong_' + info.ruleIndex);
      if (btnLong) { btnLong.innerText = t('btnRecPress'); btnLong.classList.add('btn-recording'); }
    }
    window.pywebview.api.start_record_hotkey(target);
  }

  function extractPrimaryKeyName(hkStr) {
    if (!hkStr) return '';
    const raw = String(hkStr).trim();
    if (raw.toUpperCase().endsWith('NUM+')) return 'Num+';
    if (raw.endsWith('++')) return 'Plus';
    if (raw === '+') return 'Plus';
    const parts = raw.split('+').map(s => s.trim()).filter(Boolean);
    return parts.length ? parts[parts.length - 1] : raw;
  }

  window.onHotkeyRecorded = function(target, hkStr) {
    const info = getHkTargetInfo(target);
    if (info && hkStr) {
      if (info.isRuleKey) {
        const keyOnly = extractPrimaryKeyName(hkStr);
        const inp = document.getElementById(info.inputId);
        if (inp) inp.value = keyOnly;
        const inpLong = document.getElementById('ruleTargetKeyLong_' + info.ruleIndex);
        if (inpLong) inpLong.value = keyOnly;
        const btnLong = document.getElementById('btnRecRuleKeyLong_' + info.ruleIndex);
        if (btnLong) { btnLong.innerText = t(btnLong.dataset.labelKey || 'btnRecKey'); btnLong.classList.remove('btn-recording'); }
        onAutoRuleFieldInput(false);
      } else if (info.isRuleSeq) {
        const keyOnly = extractPrimaryKeyName(hkStr);
        const inp = document.getElementById(info.inputId);
        if (inp) {
          const cur = inp.value.split(/(?:,|，|->|\s)+/).map(s => s.trim()).filter(Boolean);
          cur.push(keyOnly);
          inp.value = cur.join(', ');
        }
        onAutoRuleFieldInput(false);
      } else {
        const inp = document.getElementById(info.inputId);
        if (inp) inp.value = hkStr;
        onFieldChange();
      }
    }
    recordingTarget = null;
    resetRecButtons();
  };

  // Auto Counter & Rule Script
// Scratch 积木式自动计数、规则增删与联动交互
function getDefaultSourceCounterId() {
  const cur = state.counters[state.currentIndex];
  const other = state.counters.find(x => !cur || x.id !== cur.id);
  return other ? other.id : (cur ? cur.id : '');
}

function collectAutoRules() {
  const container = document.getElementById('autoRulesContainer');
  const c = state.counters[state.currentIndex];
  if (!container) return (c && c.auto_rules) ? c.auto_rules : [];
  const cards = container.querySelectorAll('.auto-rule-card');
  if (cards.length === 0) {
    return (c && Array.isArray(c.auto_rules) && c.auto_rules.length === 0) ? [] : ((c && c.auto_rules) || []);
  }
  const rules = [];
  cards.forEach((card, idx) => {
    const ruleId = card.dataset.ruleId || ('r_' + idx);
    const enabledEl = document.getElementById('ruleEnabled_' + idx);
    const nameEl = document.getElementById('ruleName_' + idx);
    const typeEl = document.getElementById('ruleType_' + idx);
    const keyEl = document.getElementById('ruleTargetKey_' + idx);
    const countEl = document.getElementById('rulePressCount_' + idx);
    const winEl = document.getElementById('ruleTimeWindow_' + idx);
    const durEl = document.getElementById('ruleLongDur_' + idx);
    const seqEl = document.getElementById('ruleSeqInput_' + idx);
    const timerEl = document.getElementById('ruleTimerInterval_' + idx);
    const srcCidEl = document.getElementById('ruleSourceCid_' + idx);
    const linkCondEl = document.getElementById('ruleLinkCond_' + idx);
    const linkThEl = document.getElementById('ruleLinkThreshold_' + idx);
    const actTypeEl = document.getElementById('ruleActionType_' + idx);
    const actValEl = document.getElementById('ruleActionValue_' + idx);
    const cdEl = document.getElementById('ruleCooldown_' + idx);
    const wfEl = document.getElementById('ruleWinFilter_' + idx);

    const seqRaw = seqEl ? seqEl.value : 'Q, E, R';
    const seqList = seqRaw.split(/(?:,|，|->|\s)+/).map(s => s.trim()).filter(Boolean);

    const rawActionVal = actValEl ? parseInt(actValEl.value, 10) : 1;
    const rawLinkTh = linkThEl ? parseInt(linkThEl.value, 10) : 10;
    const rawCooldown = cdEl ? parseFloat(cdEl.value) : 3.0;

    const ttype = typeEl ? typeEl.value : 'rapid_press';

    let targetKey = 'F';
    if (ttype === 'long_press') {
      const longKeyEl = document.getElementById('ruleTargetKeyLong_' + idx);
      targetKey = (longKeyEl && longKeyEl.value.trim()) ? longKeyEl.value.trim() : ((keyEl && keyEl.value.trim()) || 'E');
    } else {
      targetKey = (keyEl && keyEl.value.trim()) ? keyEl.value.trim() : 'F';
    }

    let timeWindow = 2.0;
    if (ttype === 'sequence') {
      const seqWinEl = document.getElementById('ruleTimeWindowSeq_' + idx);
      timeWindow = Math.max(0.1, parseFloat(seqWinEl ? seqWinEl.value : '2.5') || 2.5);
    } else {
      timeWindow = Math.max(0.1, parseFloat(winEl ? winEl.value : '2.0') || 2.0);
    }

    rules.push({
      id: ruleId,
      name: (nameEl && nameEl.value.trim()) ? nameEl.value.trim() : (t('ruleNamePrefix') + (idx + 1)),
      enabled: enabledEl ? enabledEl.checked : true,
      trigger_type: ttype,
      target_key: targetKey,
      press_count: Math.max(1, parseInt(countEl ? countEl.value : '3', 10) || 3),
      time_window: timeWindow,
      long_press_duration: Math.max(0.1, parseFloat(durEl ? durEl.value : '1.0') || 1.0),
      sequence_keys: seqList.length ? seqList : ['Q', 'E', 'R'],
      timer_interval: Math.max(0.2, parseFloat(timerEl ? timerEl.value : '60.0') || 60.0),
      source_counter_id: srcCidEl ? srcCidEl.value : getDefaultSourceCounterId(),
      link_condition: linkCondEl ? linkCondEl.value : 'inc_by',
      link_threshold: isNaN(rawLinkTh) ? 10 : rawLinkTh,
      action_type: actTypeEl ? actTypeEl.value : 'inc',
      action_value: isNaN(rawActionVal) ? 1 : rawActionVal,
      cooldown: isNaN(rawCooldown) ? 0 : Math.max(0, rawCooldown),
      window_filter: wfEl ? wfEl.value.trim() : ''
    });
  });
  return rules;
}

function onAutoRuleFieldInput(rerender, useDebounce = false) {
  const c = state.counters[state.currentIndex];
  if (!c) return;
  c.auto_rules = collectAutoRules();
  if (rerender) {
    renderAutoRules(c.auto_rules);
  }
  if (useDebounce) {
    schedulePreview();
  } else {
    triggerPreview();
  }
}

function moveAutoRule(idx, dir) {
  const c = state.counters[state.currentIndex];
  if (!c) return;
  c.auto_rules = collectAutoRules();
  const targetIdx = idx + dir;
  if (targetIdx < 0 || targetIdx >= c.auto_rules.length) return;
  const tmp = c.auto_rules[idx];
  c.auto_rules[idx] = c.auto_rules[targetIdx];
  c.auto_rules[targetIdx] = tmp;
  renderAutoRules(c.auto_rules);
  triggerPreview();
}

function duplicateAutoRule(idx) {
  const c = state.counters[state.currentIndex];
  if (!c) return;
  c.auto_rules = collectAutoRules();
  const src = c.auto_rules[idx];
  if (!src) return;
  const copyRule = JSON.parse(JSON.stringify(src));
  copyRule.id = 'r_' + Math.random().toString(16).slice(2, 10);
  copyRule.name = (src.name || t('ruleNamePrefix').trim()) + t('copySuffix');
  c.auto_rules.splice(idx + 1, 0, copyRule);
  renderAutoRules(c.auto_rules);
  triggerPreview();
}

function deleteAutoRule(idx) {
  const c = state.counters[state.currentIndex];
  if (!c) return;
  c.auto_rules = collectAutoRules();
  c.auto_rules.splice(idx, 1);
  renderAutoRules(c.auto_rules);
  triggerPreview();
}

function clearRuleSeq(idx) {
  const inp = document.getElementById('ruleSeqInput_' + idx);
  if (inp) {
    inp.value = '';
    onAutoRuleFieldInput(false);
  }
}

function escapeHtmlAttr(str) {
  return String(str ?? '')
    .replace(/&/g, '&amp;')
    .replace(/"/g, '&quot;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');
}

function renderAutoRules(rules) {
  const container = document.getElementById('autoRulesContainer');
  if (!container) return;
  container.innerHTML = '';
  if (!rules || rules.length === 0) {
    container.innerHTML = `<div style="color:var(--text-muted); font-size:13px; padding:18px; border:1px dashed var(--border); border-radius:8px; text-align:center;">${escapeHtmlAttr(t('noAutoRules'))}</div>`;
    return;
  }

  rules.forEach((r, i) => {
    const ttype = r.trigger_type || 'rapid_press';
    const actType = r.action_type || 'inc';
    const seqStr = Array.isArray(r.sequence_keys) ? r.sequence_keys.join(', ') : 'Q, E, R';
    const card = document.createElement('div');
    card.className = 'auto-rule-card scratch-rule';
    card.dataset.ruleId = r.id || ('r_' + i);

    card.innerHTML = buildAutoRuleCardHtml(r, i, rules.length, ttype, actType, seqStr);
    container.appendChild(card);
  });
}

function buildSourceCounterOptions(selectedId) {
  const cur = state.counters[state.currentIndex];
  const items = state.counters || [];
  if (items.length === 0) {
    return `<option value="">${escapeHtmlAttr(t('ruleNoCounters'))}</option>`;
  }
  let html = '';
  let matched = false;
  items.forEach((item) => {
    if (cur && item.id === cur.id && items.length > 1) return;
    const sel = item.id === selectedId ? 'selected' : '';
    if (sel) matched = true;
    html += `<option value="${escapeHtmlAttr(item.id)}" ${sel}>${escapeHtmlAttr(item.name || item.id)}</option>`;
  });
  if (!matched && selectedId) {
    const found = items.find(x => x.id === selectedId);
    if (found) {
      html += `<option value="${escapeHtmlAttr(found.id)}" selected>${escapeHtmlAttr(found.name || found.id)}</option>`;
    }
  }
  return html || `<option value="">${escapeHtmlAttr(t('ruleAddOtherCounters'))}</option>`;
}

function buildAutoRuleCardHtml(r, i, total, ttype, actType, seqStr) {
  return `
    <div class="scratch-header">
      <div style="display:flex; align-items:center; gap:8px; flex:1;">
        <input type="checkbox" id="ruleEnabled_${i}" ${r.enabled !== false ? 'checked' : ''} onchange="onAutoRuleFieldInput(false)">
        <span style="font-size:12px; font-weight:700; color:var(--primary);">#${i + 1}</span>
        <input type="text" id="ruleName_${i}" value="${escapeHtmlAttr(r.name || (t('ruleNamePrefix') + (i + 1)))}" placeholder="${escapeHtmlAttr(t('ruleNamePlaceholder'))}" style="width:180px; padding:4px 8px; font-size:12px;" oninput="onAutoRuleFieldInput(false, true)">
      </div>
      <div style="display:flex; align-items:center; gap:4px;">
        <button type="button" class="btn" style="padding:3px 8px; font-size:12px;" title="${escapeHtmlAttr(t('btnMoveUp'))}" ${i === 0 ? 'disabled' : ''} onclick="moveAutoRule(${i}, -1)">↑</button>
        <button type="button" class="btn" style="padding:3px 8px; font-size:12px;" title="${escapeHtmlAttr(t('btnMoveDown'))}" ${i === total - 1 ? 'disabled' : ''} onclick="moveAutoRule(${i}, 1)">↓</button>
        <button type="button" class="btn" style="padding:3px 8px; font-size:12px;" title="${escapeHtmlAttr(t('btnCopyRule'))}" onclick="duplicateAutoRule(${i})">${escapeHtmlAttr(t('copyTitle'))}</button>
        <button type="button" class="btn btn-danger" style="padding:3px 8px; font-size:12px;" title="${escapeHtmlAttr(t('btnDelRule'))}" onclick="deleteAutoRule(${i})">${escapeHtmlAttr(t('deleteTitle'))}</button>
      </div>
    </div>` + buildAutoRuleBodyHtml(r, i, ttype, actType, seqStr);
}

function buildAutoRuleBodyHtml(r, i, ttype, actType, seqStr) {
  const srcId = r.source_counter_id || getDefaultSourceCounterId();
  const linkCond = r.link_condition || 'inc_by';
  const isLink = ttype === 'counter_link';
  const triggerCls = isLink ? 'scratch-block link' : 'scratch-block trigger';
  return `
    <div class="scratch-flow">
      <div class="${triggerCls}">
        <span>${escapeHtmlAttr(t('ruleWhen'))}</span>
        <select id="ruleType_${i}" class="scratch-pill-select" onchange="onAutoRuleFieldInput(true)">
          <option value="rapid_press" ${ttype === 'rapid_press' ? 'selected' : ''}>${escapeHtmlAttr(t('ruleTypeRapid'))}</option>
          <option value="long_press" ${ttype === 'long_press' ? 'selected' : ''}>${escapeHtmlAttr(t('ruleTypeLong'))}</option>
          <option value="sequence" ${ttype === 'sequence' ? 'selected' : ''}>${escapeHtmlAttr(t('ruleTypeSeq'))}</option>
          <option value="timer" ${ttype === 'timer' ? 'selected' : ''}>${escapeHtmlAttr(t('ruleTypeTimer'))}</option>
          <option value="counter_link" ${ttype === 'counter_link' ? 'selected' : ''}>${escapeHtmlAttr(t('ruleTypeLink'))}</option>
        </select>
        <span style="display:${ttype === 'rapid_press' ? 'inline-flex' : 'none'}; align-items:center; gap:5px; flex-wrap:wrap;">
          <span>${escapeHtmlAttr(t('ruleIn'))}</span>
          <input type="number" id="ruleTimeWindow_${i}" class="scratch-pill-input" value="${r.time_window ?? 2.0}" min="0.1" max="30" step="0.1" style="width:56px;" oninput="onAutoRuleFieldInput(false, true)">
          <span>${escapeHtmlAttr(t('ruleSecPress'))}</span>
          <input type="text" id="ruleTargetKey_${i}" class="scratch-pill-input" value="${escapeHtmlAttr(r.target_key || 'F')}" style="width:66px;" oninput="onAutoRuleFieldInput(false, true)">
          <button type="button" class="btn rule-rec-btn" id="btnRecRuleKey_${i}" data-label-key="btnRecKey" style="padding:2px 7px; font-size:11.5px;" onclick="startRecord('rule_key_${i}')">${escapeHtmlAttr(t('btnRecKey'))}</button>
          <span>${escapeHtmlAttr(t('ruleReach'))}</span>
          <input type="number" id="rulePressCount_${i}" class="scratch-pill-input" value="${r.press_count ?? 3}" min="1" max="50" style="width:50px;" oninput="onAutoRuleFieldInput(false, true)">
          <span>${escapeHtmlAttr(t('ruleTimes'))}</span>
        </span>
        <span style="display:${ttype === 'long_press' ? 'inline-flex' : 'none'}; align-items:center; gap:5px; flex-wrap:wrap;">
          <span>${escapeHtmlAttr(t('ruleHold'))}</span>
          <input type="text" id="ruleTargetKeyLong_${i}" class="scratch-pill-input" value="${escapeHtmlAttr(r.target_key || 'E')}" style="width:66px;" oninput="document.getElementById('ruleTargetKey_${i}').value=this.value; onAutoRuleFieldInput(false, true)">
          <button type="button" class="btn rule-rec-btn" id="btnRecRuleKeyLong_${i}" data-label-key="btnRecKey" style="padding:2px 7px; font-size:11.5px;" onclick="startRecord('rule_key_${i}')">${escapeHtmlAttr(t('btnRecKey'))}</button>
          <span>${escapeHtmlAttr(t('ruleHoldReach'))}</span>
          <input type="number" id="ruleLongDur_${i}" class="scratch-pill-input" value="${r.long_press_duration ?? 1.0}" min="0.1" max="30" step="0.1" style="width:56px;" oninput="onAutoRuleFieldInput(false, true)">
          <span>${escapeHtmlAttr(t('ruleSec'))}</span>
        </span>
        <span style="display:${ttype === 'sequence' ? 'inline-flex' : 'none'}; align-items:center; gap:5px; flex-wrap:wrap;">
          <span>${escapeHtmlAttr(t('ruleSeqPress'))}</span>
          <input type="text" id="ruleSeqInput_${i}" class="scratch-pill-input" value="${escapeHtmlAttr(seqStr)}" placeholder="Q, E, R" style="width:118px;" oninput="onAutoRuleFieldInput(false, true)">
          <button type="button" class="btn rule-rec-btn" id="btnRecRuleSeq_${i}" data-label-key="btnRecSeq" style="padding:2px 7px; font-size:11.5px;" onclick="startRecord('rule_seq_${i}')">${escapeHtmlAttr(t('btnRecSeq'))}</button>
          <button type="button" class="btn" style="padding:2px 7px; font-size:11.5px;" onclick="clearRuleSeq(${i})">${escapeHtmlAttr(t('clear'))}</button>
          <span>${escapeHtmlAttr(t('ruleSeqLimit'))}</span>
          <input type="number" id="ruleTimeWindowSeq_${i}" class="scratch-pill-input" value="${r.time_window ?? 2.5}" min="0.2" max="30" step="0.1" style="width:54px;" oninput="document.getElementById('ruleTimeWindow_${i}').value=this.value; onAutoRuleFieldInput(false, true)">
          <span>${escapeHtmlAttr(t('ruleSec'))}</span>
        </span>
        <span style="display:${ttype === 'timer' ? 'inline-flex' : 'none'}; align-items:center; gap:5px;">
          <span>${escapeHtmlAttr(t('ruleEvery'))}</span>
          <input type="number" id="ruleTimerInterval_${i}" class="scratch-pill-input" value="${r.timer_interval ?? 60.0}" min="0.5" max="86400" step="0.5" style="width:66px;" oninput="onAutoRuleFieldInput(false, true)">
          <span>${escapeHtmlAttr(t('ruleTrigger'))}</span>
        </span>
        <span style="display:${isLink ? 'inline-flex' : 'none'}; align-items:center; gap:5px; flex-wrap:wrap;">
          <select id="ruleSourceCid_${i}" class="scratch-pill-select" onchange="onAutoRuleFieldInput(false)">${buildSourceCounterOptions(srcId)}</select>
          <select id="ruleLinkCond_${i}" class="scratch-pill-select" onchange="onAutoRuleFieldInput(false)">
            <option value="inc_by" ${linkCond === 'inc_by' ? 'selected' : ''}>${escapeHtmlAttr(t('ruleLinkIncBy'))}</option>
            <option value="dec_by" ${linkCond === 'dec_by' ? 'selected' : ''}>${escapeHtmlAttr(t('ruleLinkDecBy'))}</option>
            <option value="reach_gte" ${linkCond === 'reach_gte' ? 'selected' : ''}>${escapeHtmlAttr(t('ruleLinkGte'))}</option>
            <option value="reach_lte" ${linkCond === 'reach_lte' ? 'selected' : ''}>${escapeHtmlAttr(t('ruleLinkLte'))}</option>
            <option value="reach_eq" ${linkCond === 'reach_eq' ? 'selected' : ''}>${escapeHtmlAttr(t('ruleLinkEq'))}</option>
          </select>
          <input type="number" id="ruleLinkThreshold_${i}" class="scratch-pill-input" value="${r.link_threshold ?? 10}" step="1" style="width:62px;" oninput="onAutoRuleFieldInput(false, true)">
        </span>
      </div>
      <div class="scratch-block action">
        <span>${escapeHtmlAttr(t('ruleThen'))}</span>
        <select id="ruleActionType_${i}" class="scratch-pill-select" onchange="onAutoRuleFieldInput(true)">
          <option value="inc" ${actType === 'inc' ? 'selected' : ''}>${escapeHtmlAttr(t('ruleActInc'))}</option>
          <option value="dec" ${actType === 'dec' ? 'selected' : ''}>${escapeHtmlAttr(t('ruleActDec'))}</option>
          <option value="reset" ${actType === 'reset' ? 'selected' : ''}>${escapeHtmlAttr(t('ruleActReset'))}</option>
          <option value="set" ${actType === 'set' ? 'selected' : ''}>${escapeHtmlAttr(t('ruleActSet'))}</option>
        </select>
        <span style="display:${actType === 'reset' ? 'none' : 'inline-flex'}; align-items:center;">
          <input type="number" id="ruleActionValue_${i}" class="scratch-pill-input" value="${r.action_value ?? 1}" step="1" style="width:56px;" oninput="onAutoRuleFieldInput(false, true)">
        </span>
      </div>
      <div class="scratch-block cooldown">
        <span>${escapeHtmlAttr(t('ruleCooldown'))}</span>
        <input type="number" id="ruleCooldown_${i}" class="scratch-pill-input" value="${r.cooldown ?? 3.0}" min="0" max="3600" step="0.5" style="width:54px;" oninput="onAutoRuleFieldInput(false, true)">
        <span>${escapeHtmlAttr(t('ruleNoRepeat'))}</span>
      </div>
    </div>
    <div class="scratch-block filter">
      <span style="white-space:nowrap;">${escapeHtmlAttr(t('ruleTargetWin'))}</span>
      <input type="text" id="ruleWinFilter_${i}" value="${escapeHtmlAttr(r.window_filter || '')}" placeholder="${escapeHtmlAttr(t('ruleWinFilterPlaceholder'))}" style="flex:1; min-width:160px; padding:4px 8px; font-size:12px; background:#fff;" oninput="onAutoRuleFieldInput(false, true)">
      <button type="button" class="btn" style="padding:3px 9px; font-size:12px;" onclick="openProcessPicker(${i})">${escapeHtmlAttr(t('ruleSelectProcBtn'))}</button>
      <button type="button" class="btn" style="padding:3px 8px; font-size:12px;" onclick="clearRuleWindowFilter(${i})">${escapeHtmlAttr(t('ruleGlobalBtn'))}</button>
    </div>`;
}

let processPickerRuleIndex = -1;
let cachedProcesses = [];

function clearRuleWindowFilter(idx) {
  const inp = document.getElementById('ruleWinFilter_' + idx);
  if (inp) {
    inp.value = '';
    onAutoRuleFieldInput(false);
  }
}

async function openProcessPicker(ruleIdx) {
  processPickerRuleIndex = ruleIdx;
  document.getElementById('procSearchInput').value = '';
  document.getElementById('processPickerModal').classList.add('open');
  await refreshProcessPicker();
}

function closeProcessPicker() {
  document.getElementById('processPickerModal').classList.remove('open');
  processPickerRuleIndex = -1;
}

async function refreshProcessPicker() {
  const listEl = document.getElementById('procPickerList');
  listEl.innerHTML = `<div style="padding:14px; text-align:center; color:var(--text-muted); font-size:12px;">${escapeHtmlAttr(t('procScanning'))}</div>`;
  try {
    const items = await window.pywebview.api.list_running_processes();
    cachedProcesses = Array.isArray(items) ? items : [];
  } catch (e) {
    cachedProcesses = [];
  }
  filterProcessList();
}

function filterProcessList() {
  const listEl = document.getElementById('procPickerList');
  const kw = (document.getElementById('procSearchInput').value || '').trim().toLowerCase();
  const filtered = cachedProcesses.filter(it => {
    if (!kw) return true;
    return (it.process_name || '').toLowerCase().includes(kw) || (it.window_title || '').toLowerCase().includes(kw);
  });
  if (filtered.length === 0) {
    listEl.innerHTML = `<div style="padding:14px; text-align:center; color:var(--text-muted); font-size:12px;">${escapeHtmlAttr(t('procNotFound'))}</div>`;
    return;
  }
  listEl.innerHTML = '';
  filtered.forEach((it) => {
    const row = document.createElement('div');
    row.className = 'proc-item';

    const info = document.createElement('div');
    info.className = 'proc-item-info';
    info.onclick = () => selectProcessFilterValue(it.process_name);

    const exe = document.createElement('div');
    exe.className = 'proc-item-exe';
    exe.innerText = it.process_name;

    const title = document.createElement('div');
    title.className = 'proc-item-title';
    title.innerText = it.window_title;
    title.title = it.window_title;

    info.appendChild(exe);
    info.appendChild(title);

    const btns = document.createElement('div');
    btns.style.cssText = 'display:flex; gap:4px; flex-shrink:0;';

    const btnProc = document.createElement('button');
    btnProc.type = 'button';
    btnProc.className = 'btn btn-primary';
    btnProc.style.cssText = 'padding:3px 8px; font-size:11.5px;';
    btnProc.innerText = t('procSelectProc');
    btnProc.onclick = () => selectProcessFilterValue(it.process_name);

    const btnTitle = document.createElement('button');
    btnTitle.type = 'button';
    btnTitle.className = 'btn';
    btnTitle.style.cssText = 'padding:3px 8px; font-size:11.5px;';
    btnTitle.innerText = t('procSelectTitle');
    btnTitle.onclick = () => selectProcessFilterValue(it.window_title);

    btns.appendChild(btnProc);
    btns.appendChild(btnTitle);
    row.appendChild(info);
    row.appendChild(btns);
    listEl.appendChild(row);
  });
}

function selectProcessFilterValue(val) {
  if (processPickerRuleIndex >= 0) {
    const inp = document.getElementById('ruleWinFilter_' + processPickerRuleIndex);
    if (inp) {
      inp.value = val || '';
      onAutoRuleFieldInput(false);
    }
  }
  closeProcessPicker();
}

function addAutoRule() {
  const c = state.counters[state.currentIndex];
  if (!c) return;
  c.auto_rules = collectAutoRules();
  c.auto_rules.push({
    id: 'r_' + Math.random().toString(16).slice(2, 10),
    name: t('ruleNamePrefix') + (c.auto_rules.length + 1),
    enabled: true,
    trigger_type: 'rapid_press',
    target_key: 'F',
    press_count: 3,
    time_window: 2.0,
    long_press_duration: 1.0,
    sequence_keys: ['Q', 'E', 'R'],
    timer_interval: 60.0,
    source_counter_id: getDefaultSourceCounterId(),
    link_condition: 'inc_by',
    link_threshold: 10,
    action_type: 'inc',
    action_value: 1,
    cooldown: 3.0,
    window_filter: ''
  });
  document.getElementById('fEnableAuto').checked = true;
  c.enable_auto_count = true;
  renderAutoRules(c.auto_rules);
  onFieldChange();
}

function addAutoRuleFromPreset(presetKey) {
  if (!presetKey) return;
  const c = state.counters[state.currentIndex];
  if (!c) return;
  c.auto_rules = collectAutoRules();
  const presets = {
    rapid_f: {
      name: t('presetRapidFName'),
      trigger_type: 'rapid_press',
      target_key: 'F',
      press_count: 3,
      time_window: 2.0,
      action_type: 'inc',
      action_value: 1,
      cooldown: 3.0
    },
    long_e: {
      name: t('presetLongEName'),
      trigger_type: 'long_press',
      target_key: 'E',
      long_press_duration: 1.2,
      action_type: 'inc',
      action_value: 1,
      cooldown: 2.0
    },
    seq_qer: {
      name: t('presetSeqQerName'),
      trigger_type: 'sequence',
      sequence_keys: ['Q', 'E', 'R'],
      time_window: 2.5,
      action_type: 'inc',
      action_value: 1,
      cooldown: 3.0
    },
    mouse4_rapid: {
      name: t('presetMouse4Name'),
      trigger_type: 'rapid_press',
      target_key: 'Mouse4',
      press_count: 2,
      time_window: 1.5,
      action_type: 'inc',
      action_value: 1,
      cooldown: 2.0
    },
    timer_60: {
      name: t('presetTimer60Name'),
      trigger_type: 'timer',
      timer_interval: 60.0,
      action_type: 'inc',
      action_value: 1,
      cooldown: 0.0
    },
    link_10: {
      name: t('presetLink10Name'),
      trigger_type: 'counter_link',
      source_counter_id: getDefaultSourceCounterId(),
      link_condition: 'inc_by',
      link_threshold: 10,
      action_type: 'inc',
      action_value: 1,
      cooldown: 0.0
    }
  };
  const tpl = presets[presetKey];
  if (!tpl) return;
  c.auto_rules.push(Object.assign({
    id: 'r_' + Math.random().toString(16).slice(2, 10),
    enabled: true,
    target_key: 'F',
    press_count: 3,
    time_window: 2.0,
    long_press_duration: 1.0,
    sequence_keys: ['Q', 'E', 'R'],
    timer_interval: 60.0,
    source_counter_id: getDefaultSourceCounterId(),
    link_condition: 'inc_by',
    link_threshold: 10,
    action_type: 'inc',
    action_value: 1,
    cooldown: 3.0,
    window_filter: ''
  }, tpl));
  document.getElementById('fEnableAuto').checked = true;
  c.enable_auto_count = true;
  renderAutoRules(c.auto_rules);
  onFieldChange();
}

// 目标选择弹窗批量复制与状态更新
let copyTargetType = 'css';

function openCopyTargetModal(type) {
  saveFormToModel();
  const cur = state.counters[state.currentIndex];
  if (!cur) return;
  if (state.counters.length <= 1) {
    setStatus(t('statusNoOtherCounters'));
    return;
  }
  copyTargetType = type;
  const titleEl = document.getElementById('copyModalTitle');
  const summaryEl = document.getElementById('copyModalSourceSummary');
  const listEl = document.getElementById('copyTargetList');

  if (type === 'css') {
    titleEl.innerText = t('copyModalTitleCss');
    const cssLen = (cur.custom_css || '').length;
    summaryEl.innerText = t('copyModalSummaryCss', (cur.name || t('defaultCounterName')), (cur.enable_custom_css ? t('enabled') : t('disabled')), cssLen);
  } else {
    titleEl.innerText = t('copyModalTitleRule');
    const scriptLen = (cur.custom_rule_script || '').length;
    summaryEl.innerText = t('copyModalSummaryRule', (cur.name || t('defaultCounterName')), (cur.enable_custom_rule_script ? t('enabled') : t('disabled')), scriptLen);
  }

  let html = '';
  state.counters.forEach((c, idx) => {
    if (idx === state.currentIndex) return;
    let hasConfig = false;
    let statusText = '';
    if (type === 'css') {
      hasConfig = Boolean((c.custom_css && c.custom_css.trim().length > 0) || c.enable_custom_css);
      statusText = hasConfig ? (c.enable_custom_css ? t('hasCssEnabled') : t('hasCssDisabled')) : t('empty');
    } else {
      hasConfig = Boolean((c.custom_rule_script && c.custom_rule_script.trim().length > 0) || c.enable_custom_rule_script);
      statusText = hasConfig ? (c.enable_custom_rule_script ? t('hasRuleEnabled') : t('hasRuleDisabled')) : t('empty');
    }
    const badgeClass = hasConfig ? 'copy-target-badge has-config' : 'copy-target-badge empty';

    html += `<div class="copy-target-item">
      <label style="display:flex; align-items:center; gap:8px; cursor:pointer; flex:1; min-width:0;">
        <input type="checkbox" class="copy-target-cb" data-idx="${idx}" data-has-config="${hasConfig ? '1' : '0'}" onchange="updateCopyModalFooter()">
        <span style="font-weight:600; text-overflow:ellipsis; overflow:hidden; white-space:nowrap;">${escapeHtmlAttr(c.name || t('defaultCounterName'))} (${c.value})</span>
      </label>
      <span class="${badgeClass}">${escapeHtmlAttr(statusText)}</span>
    </div>`;
  });
  listEl.innerHTML = html;
  document.getElementById('copyTargetModal').classList.add('open');
  updateCopyModalFooter();
}

function closeCopyTargetModal() {
  document.getElementById('copyTargetModal').classList.remove('open');
}

function toggleSelectAllCopyTargets(selectAll) {
  document.querySelectorAll('.copy-target-cb').forEach(cb => {
    cb.checked = selectAll;
  });
  updateCopyModalFooter();
}

function updateCopyModalFooter() {
  const checkedCbs = Array.from(document.querySelectorAll('.copy-target-cb:checked'));
  const count = checkedCbs.length;
  const btn = document.getElementById('btnConfirmCopyTarget');
  btn.disabled = count === 0;
  btn.innerText = count > 0 ? t('confirmOverwriteN', count) : t('confirmOverwrite');

  let riskCount = 0;
  checkedCbs.forEach(cb => {
    if (cb.dataset.hasConfig === '1') riskCount++;
  });

  const riskEl = document.getElementById('copyModalRiskWarning');
  if (riskCount > 0) {
    riskEl.innerText = t('riskWarning', riskCount);
  } else {
    riskEl.innerText = '';
  }
}

function confirmCopyTarget() {
  saveFormToModel();
  const cur = state.counters[state.currentIndex];
  if (!cur) return;
  const checkedCbs = Array.from(document.querySelectorAll('.copy-target-cb:checked'));
  if (checkedCbs.length === 0) return;

  checkedCbs.forEach(cb => {
    const idx = parseInt(cb.dataset.idx, 10);
    const target = state.counters[idx];
    if (target) {
      if (copyTargetType === 'css') {
        target.enable_custom_css = cur.enable_custom_css;
        target.custom_css = cur.custom_css;
        target.css_template_name = cur.css_template_name;
      } else {
        target.enable_custom_rule_script = cur.enable_custom_rule_script;
        target.custom_rule_script = cur.custom_rule_script;
        target.rule_script_template_name = cur.rule_script_template_name;
      }
    }
  });

  closeCopyTargetModal();
  triggerPreview();
  if (copyTargetType === 'css') {
    setStatus(t('statusCopiedCssToOthers', checkedCbs.length));
  } else {
    setStatus(t('statusCopiedRuleToOthers', checkedCbs.length));
  }
}
  function onRuleScriptInput() {
    clearTimeout(ruleScriptTimer);
    ruleScriptTimer = setTimeout(() => {
      saveFormToModel();
      validateRuleScript();
      triggerPreview();
    }, 300);
  }

  async function validateRuleScript() {
    const script = document.getElementById('fRuleScript').value;
    const statusEl = document.getElementById('ruleScriptStatus');
    if (!script.trim()) {
      statusEl.innerText = '';
      return;
    }
    if (window.pywebview && window.pywebview.api) {
      const res = await window.pywebview.api.validate_rule_script(script);
      if (res && res.ok) {
        statusEl.innerText = t('statusRuleValid');
        statusEl.style.color = 'var(--success)';
      } else {
        statusEl.innerText = t('statusRuleInvalid', (res ? res.error : ''));
        statusEl.style.color = 'var(--danger)';
      }
    }
  }

  document.getElementById('fRuleScript').addEventListener('keydown', function(e) {
    if (e.key === 'Tab') {
      e.preventDefault();
      const start = this.selectionStart;
      const end = this.selectionEnd;
      this.value = this.value.substring(0, start) + '    ' + this.value.substring(end);
      this.selectionStart = this.selectionEnd = start + 4;
      onRuleScriptInput();
    }
  });

  function renderRulePresets() {
    const sel = document.getElementById('rulePresetSelect');
    sel.innerHTML = `<option value="">${escapeHtmlAttr(t('rulePresetDefault'))}</option>`;

    const gBuiltin = document.createElement('optgroup');
    gBuiltin.label = t('optBuiltin');
    for (const name of Object.keys(state.rulePresets || {})) {
      const opt = document.createElement('option');
      opt.value = 'builtin:' + name;
      opt.innerText = displayPresetName(name);
      gBuiltin.appendChild(opt);
    }
    sel.appendChild(gBuiltin);

    const gCustom = document.createElement('optgroup');
    gCustom.label = t('optCustom');
    gCustom.id = 'customRuleTemplateGroup';
    renderCustomRuleTemplateOptions(gCustom);
    sel.appendChild(gCustom);

    updateRuleTemplateSelectValue();
  }

  function renderCustomRuleTemplateOptions(group) {
    group.innerHTML = '';
    const names = Object.keys(state.customRuleTemplates || {}).sort();
    if (names.length === 0) {
      const opt = document.createElement('option');
      opt.disabled = true;
      opt.innerText = t('optNoCustom');
      group.appendChild(opt);
    } else {
      for (const name of names) {
        const opt = document.createElement('option');
        opt.value = 'custom:' + name;
        opt.innerText = name;
        group.appendChild(opt);
      }
    }
  }

  function updateRuleTemplateSelectValue() {
    const c = state.counters[state.currentIndex];
    const sel = document.getElementById('rulePresetSelect');
    const delBtn = document.getElementById('btnDeleteRuleTemplate');
    if (c && c.rule_script_template_name) {
      sel.value = c.rule_script_template_name;
      delBtn.disabled = !c.rule_script_template_name.startsWith('custom:');
    } else {
      sel.value = '';
      delBtn.disabled = true;
    }
  }

  function applyRulePreset(val) {
    if (!val) return;
    let script = '';
    if (val.startsWith('builtin:')) {
      script = (state.rulePresets || {})[val.substring(8)] || '';
    } else if (val.startsWith('custom:')) {
      script = (state.customRuleTemplates || {})[val.substring(7)] || '';
    }
    if (script) {
      document.getElementById('fEnableRuleScript').checked = true;
      document.getElementById('fRuleScript').value = script;
      onFieldChange();
      validateRuleScript();
    }
  }

  function openSaveRuleTemplateModal() {
    const c = state.counters[state.currentIndex];
    const input = document.getElementById('ruleTplNameInput');
    if (c && c.rule_script_template_name && c.rule_script_template_name.startsWith('custom:')) {
      input.value = c.rule_script_template_name.substring(7);
    } else {
      input.value = '';
    }
    document.getElementById('saveRuleTemplateModal').classList.add('open');
    updateRuleTemplateModalHint();
    input.focus();
  }

  function closeSaveRuleTemplateModal() {
    document.getElementById('saveRuleTemplateModal').classList.remove('open');
  }

  function updateRuleTemplateModalHint() {
    const name = document.getElementById('ruleTplNameInput').value.trim();
    const hint = document.getElementById('ruleTplSaveHint');
    if (!name) {
      hint.innerText = '';
    } else if (state.customRuleTemplates[name]) {
      hint.innerText = t('tplNameExists');
      hint.style.color = 'var(--danger)';
    } else {
      hint.innerText = t('ruleTplNameNew');
      hint.style.color = 'var(--success)';
    }
  }

  async function confirmSaveRuleTemplate() {
    const name = document.getElementById('ruleTplNameInput').value.trim();
    if (!name) return;
    const script = document.getElementById('fRuleScript').value;
    state.customRuleTemplates[name] = script;

    const res = await window.pywebview.api.save_custom_rule_templates(state.customRuleTemplates);
    if (res && res.ok) {
      state.customRuleTemplates = res.templates;
      const c = state.counters[state.currentIndex];
      if (c) c.rule_script_template_name = 'custom:' + name;
      renderRulePresets();
      closeSaveRuleTemplateModal();
      setStatus(t('statusRuleTplSaved', name));
    }
  }

  async function deleteSelectedRuleTemplate() {
    const sel = document.getElementById('rulePresetSelect');
    const val = sel.value;
    if (!val || !val.startsWith('custom:')) return;
    const name = val.substring(7);
    if (!confirm(t('confirmDelRuleTpl', name))) return;

    delete state.customRuleTemplates[name];
    const res = await window.pywebview.api.save_custom_rule_templates(state.customRuleTemplates);
    if (res && res.ok) {
      state.customRuleTemplates = res.templates;
      state.counters.forEach(c => {
        if (c.rule_script_template_name === val) c.rule_script_template_name = '';
      });
      renderRulePresets();
      setStatus(t('statusRuleTplDeleted', name));
    }
  }

  function clearRuleScript() {
    document.getElementById('fRuleScript').value = '';
    document.getElementById('fEnableRuleScript').checked = false;
    document.getElementById('rulePresetSelect').value = '';
    document.getElementById('ruleScriptStatus').innerText = '';
    onFieldChange();
  }

  function copyRuleToOthers() {
    openCopyTargetModal('rule');
  }
  async function copyAiRuleDoc() {
    const ok = await window.pywebview.api.copy_ai_rule_doc();
    const btn = document.getElementById('btnCopyAiRuleDoc');
    if (ok) {
      if (btn) btn.innerText = t('copyAiDocSuccess');
      setStatus(t('statusCopiedAiRule'));
      if (btn) setTimeout(() => { btn.innerText = t('copyAiDocBtnText'); }, 2200);
    } else {
      setStatus(t('statusCopyAiRuleFailed'), true);
    }
  }
  function toggleRuleDocDrawer() {
    document.getElementById('ruleDocDrawer').classList.toggle('open');
  }

  window.onCounterValueUpdated = function(counterId, newVal) {
    const c = state.counters.find(x => x.id === counterId);
    if (c) {
      c.value = newVal;
      const cur = state.counters[state.currentIndex];
      if (cur && cur.id === counterId) {
        // 如果当前正在编辑该计数器，且输入框没有焦点，则更新输入框
        const valInput = document.getElementById('fValue');
        if (document.activeElement !== valInput) {
          valInput.value = newVal;
        }
      }
      renderSidebar();
    }
  };

  function clearHotkey(target) {
    const info = getHkTargetInfo(target);
    if (info) {
      document.getElementById(info.inputId).value = '';
      onFieldChange();
    }
  }

  // Screen Color Picker
  function toggleScreenPicker(target) {
    if (pickingTarget === target) {
      window.pywebview.api.cancel_color_picker();
      pickingTarget = null;
      updatePickerButtons();
      return;
    }
    pickingTarget = target;
    updatePickerButtons();
    window.pywebview.api.start_color_picker(target);
  }

  function updatePickerButtons() {
    ['bg', 'fg'].forEach(tKey => {
      const btn = document.getElementById('btnPick' + (tKey === 'bg' ? 'Bg' : 'Fg'));
      if (pickingTarget === tKey) {
        btn.innerText = t('colorPicking');
        btn.classList.add('picking');
      } else {
        btn.innerText = t('colorPickBtn');
        btn.classList.remove('picking');
      }
    });
  }

  window.onColorPicked = function(target, hex, isFinal) {
    if (hex) {
      updateColor(target, hex);
    }
    if (isFinal) {
      pickingTarget = null;
      updatePickerButtons();
    }
  };

  // HSV Picker Logic
  function initHsvPicker() {
    const svCanvas = document.getElementById('svCanvas');
    const hueCanvas = document.getElementById('hueCanvas');
    
    drawHueCanvas(hueCanvas);
    
    const handleSv = (e) => {
      if (e.buttons !== 1) return;
      const rect = svCanvas.getBoundingClientRect();
      hsvState.s = Math.max(0, Math.min(1, (e.clientX - rect.left) / rect.width));
      hsvState.v = Math.max(0, Math.min(1, 1 - (e.clientY - rect.top) / rect.height));
      updateHsvUI();
    };
    svCanvas.addEventListener('pointerdown', (e) => { svCanvas.setPointerCapture(e.pointerId); handleSv(e); });
    svCanvas.addEventListener('pointermove', handleSv);

    const handleHue = (e) => {
      if (e.buttons !== 1) return;
      const rect = hueCanvas.getBoundingClientRect();
      hsvState.h = Math.max(0, Math.min(1, (e.clientX - rect.left) / rect.width));
      updateHsvUI();
    };
    hueCanvas.addEventListener('pointerdown', (e) => { hueCanvas.setPointerCapture(e.pointerId); handleHue(e); });
    hueCanvas.addEventListener('pointermove', handleHue);
  }

  function drawHueCanvas(canvas) {
    const ctx = canvas.getContext('2d');
    const grad = ctx.createLinearGradient(0, 0, canvas.width, 0);
    for (let i = 0; i <= 360; i += 30) {
      grad.addColorStop(i / 360, `hsl(${i}, 100%, 50%)`);
    }
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, canvas.width, canvas.height);
  }

  function drawSvCanvas(canvas, h) {
    const ctx = canvas.getContext('2d');
    ctx.fillStyle = `hsl(${h * 360}, 100%, 50%)`;
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    const whiteGrad = ctx.createLinearGradient(0, 0, canvas.width, 0);
    whiteGrad.addColorStop(0, 'white');
    whiteGrad.addColorStop(1, 'transparent');
    ctx.fillStyle = whiteGrad;
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    const blackGrad = ctx.createLinearGradient(0, 0, 0, canvas.height);
    blackGrad.addColorStop(0, 'transparent');
    blackGrad.addColorStop(1, 'black');
    ctx.fillStyle = blackGrad;
    ctx.fillRect(0, 0, canvas.width, canvas.height);
  }

  function updateHsvUI(syncColor = true) {
    const svCanvas = document.getElementById('svCanvas');
    drawSvCanvas(svCanvas, hsvState.h);
    
    document.getElementById('svCursor').style.left = (hsvState.s * 100) + '%';
    document.getElementById('svCursor').style.top = ((1 - hsvState.v) * 100) + '%';
    document.getElementById('hueCursor').style.left = (hsvState.h * 100) + '%';
    
    const hex = hsvToHex(hsvState.h, hsvState.s, hsvState.v);
    document.getElementById('pickerPreviewDot').style.backgroundColor = hex;
    document.getElementById('pickerHexInput').value = hex;
    
    if (syncColor) {
      updateColor(hsvState.target, hex);
    }
  }

  function toggleColorPicker(target, btn) {
    const pop = document.getElementById('hsvPickerPopover');
    if (hsvState.isOpen && hsvState.target === target) {
      closeColorPicker();
      return;
    }
    hsvState.target = target;
    hsvState.isOpen = true;
    
    const rect = btn.getBoundingClientRect();
    const popWidth = 248;
    let left = rect.left;
    if (left + popWidth > window.innerWidth - 12) {
      left = Math.max(12, window.innerWidth - popWidth - 12);
    }
    let top = rect.bottom + 8;
    if (top + 210 > window.innerHeight - 12) {
      top = Math.max(12, rect.top - 210);
    }
    pop.style.left = left + 'px';
    pop.style.top = top + 'px';
    pop.classList.add('open');
    
    const currentHex = document.getElementById('f' + (target === 'bg' ? 'BgColor' : 'FgColor')).value;
    const [h, s, v] = hexToHsv(currentHex);
    hsvState.h = h; hsvState.s = s; hsvState.v = v;
    updateHsvUI(false);
  }

  function closeColorPicker() {
    document.getElementById('hsvPickerPopover').classList.remove('open');
    hsvState.isOpen = false;
  }

  function onPickerHexInput(val) {
    if (/^#?[0-9A-F]{3}$/i.test(val) || /^#?[0-9A-F]{6}$/i.test(val)) {
      let hex = val.startsWith('#') ? val : '#' + val;
      if (hex.length === 4) {
        hex = '#' + hex[1] + hex[1] + hex[2] + hex[2] + hex[3] + hex[3];
      }
      if (hex.length === 7) {
        const [h, s, v] = hexToHsv(hex);
        hsvState.h = h; hsvState.s = s; hsvState.v = v;
        updateHsvUI(true);
      }
    }
  }

  // Color Conversion Helpers
  function hsvToHex(h, s, v) {
    let r, g, b;
    let i = Math.floor(h * 6);
    let f = h * 6 - i;
    let p = v * (1 - s);
    let q = v * (1 - f * s);
    let t = v * (1 - (1 - f) * s);
    switch (i % 6) {
      case 0: r = v, g = t, b = p; break;
      case 1: r = q, g = v, b = p; break;
      case 2: r = p, g = v, b = t; break;
      case 3: r = p, g = q, b = v; break;
      case 4: r = t, g = p, b = v; break;
      case 5: r = v, g = p, b = q; break;
    }
    const toHex = x => Math.round((x || 0) * 255).toString(16).padStart(2, '0').toUpperCase();
    return `#${toHex(r)}${toHex(g)}${toHex(b)}`;
  }

  function hexToHsv(hex) {
    if (!hex || typeof hex !== 'string') return [0, 0, 0];
    let cleanHex = hex.trim().toUpperCase();
    if (!cleanHex.startsWith('#')) cleanHex = '#' + cleanHex;
    if (/^#[0-9A-F]{3}$/i.test(cleanHex)) {
      cleanHex = '#' + cleanHex[1] + cleanHex[1] + cleanHex[2] + cleanHex[2] + cleanHex[3] + cleanHex[3];
    }
    if (!/^#[0-9A-F]{6}$/i.test(cleanHex)) return [0, 0, 0];

    let r = parseInt(cleanHex.slice(1, 3), 16) / 255;
    let g = parseInt(cleanHex.slice(3, 5), 16) / 255;
    let b = parseInt(cleanHex.slice(5, 7), 16) / 255;
    let max = Math.max(r, g, b), min = Math.min(r, g, b);
    let h = 0, s = 0, v = max;
    let d = max - min;
    s = max === 0 ? 0 : d / max;
    if (max === min) {
      h = 0;
    } else {
      switch (max) {
        case r: h = (g - b) / d + (g < b ? 6 : 0); break;
        case g: h = (b - r) / d + 2; break;
        case b: h = (r - g) / d + 4; break;
      }
      h /= 6;
    }
    return [isNaN(h) ? 0 : h, isNaN(s) ? 0 : s, isNaN(v) ? 0 : v];
  }

  // Template Management
  function openSaveTemplateModal() {
    const c = state.counters[state.currentIndex];
    const input = document.getElementById('tplNameInput');
    if (c.css_template_name && c.css_template_name.startsWith('custom:')) {
      input.value = c.css_template_name.substring(7);
    } else {
      input.value = '';
    }
    document.getElementById('saveTemplateModal').classList.add('open');
    updateTemplateModalHint();
    input.focus();
  }

  function closeSaveTemplateModal() {
    document.getElementById('saveTemplateModal').classList.remove('open');
  }

  function updateTemplateModalHint() {
    const name = document.getElementById('tplNameInput').value.trim();
    const hint = document.getElementById('tplSaveHint');
    if (!name) {
      hint.innerText = '';
    } else if (state.customCssTemplates[name]) {
      hint.innerText = t('tplNameExists');
      hint.style.color = 'var(--danger)';
    } else {
      hint.innerText = t('tplNameNew');
      hint.style.color = 'var(--success)';
    }
  }

  async function confirmSaveTemplate() {
    const name = document.getElementById('tplNameInput').value.trim();
    if (!name) return;
    const css = document.getElementById('fCustomCss').value;
    state.customCssTemplates[name] = css;
    
    const res = await window.pywebview.api.save_custom_templates(state.customCssTemplates);
    if (res && res.ok) {
      state.customCssTemplates = res.templates;
      const c = state.counters[state.currentIndex];
      c.css_template_name = 'custom:' + name;
      renderPresets();
      closeSaveTemplateModal();
      setStatus(t('statusTplSaved', name));
    }
  }

  async function deleteSelectedTemplate() {
    const sel = document.getElementById('cssPresetSelect');
    const val = sel.value;
    if (!val || !val.startsWith('custom:')) return;
    const name = val.substring(7);
    if (!confirm(t('confirmDelTpl', name))) return;
    
    delete state.customCssTemplates[name];
    const res = await window.pywebview.api.save_custom_templates(state.customCssTemplates);
    if (res && res.ok) {
      state.customCssTemplates = res.templates;
      state.counters.forEach(c => {
        if (c.css_template_name === val) c.css_template_name = '';
      });
      renderPresets();
      setStatus(t('statusTplDeleted', name));
    }
  }

  // Global Actions
  async function saveAll() {
    saveFormToModel();
    const res = await window.pywebview.api.save_config({
      language: state.language,
      global_toggle_click_through: state.global_toggle_click_through,
      strict_single_key_hotkeys: state.strict_single_key_hotkeys,
      obs_server_enabled: state.obs_server_enabled,
      obs_server_port: state.obs_server_port,
      counters: state.counters,
      custom_css_templates: state.customCssTemplates,
      custom_rule_templates: state.customRuleTemplates
    });
    if (res && res.obs_status) {
      state.obs_status = res.obs_status;
      renderObsSection();
    }
    if (res && res.ok) {
      setStatus(t('statusSaved'));
    } else {
      setStatus((res && res.error) || t('statusSaveFailed'), true);
    }
  }

  async function restoreDefault() {
    if (!confirm(t('confirmRestore'))) return;
    const res = await window.pywebview.api.restore_default();
    if (res && res.ok && res.config) {
      state.language = res.config.language || 'zh-CN';
      state.global_toggle_click_through = res.config.global_toggle_click_through || '';
      state.strict_single_key_hotkeys = res.config.strict_single_key_hotkeys !== false;
      state.obs_server_enabled = !!res.config.obs_server_enabled;
      state.obs_server_port = res.config.obs_server_port || 18765;
      state.obs_status = res.obs_status || { running: false, port: state.obs_server_port, error: '' };
      state.counters = res.config.counters || [];
      state.customCssTemplates = res.config.custom_css_templates || {};
      state.customRuleTemplates = res.config.custom_rule_templates || {};
      state.currentIndex = 0;
      if (typeof res.ai_doc === 'string') {
        state.aiDoc = res.ai_doc;
        const d1 = document.getElementById('docDrawer');
        if (d1) d1.innerText = state.aiDoc;
      }
      if (typeof res.ai_rule_doc === 'string') {
        state.aiRuleDoc = res.ai_rule_doc;
        const d2 = document.getElementById('ruleDocDrawer');
        if (d2) d2.innerText = state.aiRuleDoc;
      }
      applyLanguage(state.language, true);
      renderHeader();
      renderPresets();
      renderRulePresets();
      renderSidebar();
      renderObsSection();
      loadCurrentForm();
      onFieldChange();
      setStatus(t('statusRestored'));
    }
  }

  function cancelAndClose() {
    window.pywebview.api.cancel_and_close();
  }

  function relaunchAdmin() {
    window.pywebview.api.relaunch_admin();
  }

  function setStatus(msg, isError) {
    const el = document.getElementById('statusMsg');
    el.innerText = msg;
    el.className = 'status-msg' + (isError ? ' status-err' : '');
  }