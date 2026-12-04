import unittest
from counter_app.auto_counter import (
    AutoCounterRule,
    AutoCounterEngine,
    PRESET_RULE_SCRIPTS,
    ScriptHistoryManager,
    ScriptContext,
    validate_python_script,
    get_ai_auto_counter_doc,
)
from counter_app.config import CounterItem
from counter_app.hotkeys import KEY_NAMES


class TestAutoCounter(unittest.TestCase):
    def test_rule_serialization(self):
        rule = AutoCounterRule(name="测试规则", press_count=5)
        d = rule.to_dict()
        rule2 = AutoCounterRule.from_dict(d)
        self.assertEqual(rule2.name, "测试规则")
        self.assertEqual(rule2.press_count, 5)

    def test_script_validation_passes_with_keyword_args_and_negative_return(self):
        code = '''
def on_event(ctx):
    if ctx.event_type == "key_down" and ctx.key == "F":
        if ctx.pressed_count("F", within_sec=2.0) >= 3:
            if not ctx.in_cooldown(tag="cooldown"):
                ctx.start_cooldown(2.0, tag="cooldown")
                ctx.clear_history("F")
                return -1
    return 0
'''
        ok, msg = validate_python_script(code)
        self.assertTrue(ok, msg)

    def test_preset_rule_scripts_all_pass_validation(self):
        self.assertTrue(len(PRESET_RULE_SCRIPTS) >= 1)
        self.assertIn("倒计时", PRESET_RULE_SCRIPTS)
        for name, script in PRESET_RULE_SCRIPTS.items():
            ok, msg = validate_python_script(script)
            self.assertTrue(ok, f"Preset '{name}' failed validation: {msg}")

    def test_script_validation_rejects_dangerous(self):
        for bad_code in [
            "import os\ndef on_event(ctx):\n    return 0",
            "from math import sin\ndef on_event(ctx):\n    return 0",
            "def on_event(ctx):\n    try:\n        return 0\n    except Exception:\n        return 0",
            "def on_event(ctx):\n    eval('1+1')\n    return 0",
            "def on_event(ctx):\n    return ctx.__class__",
            "def on_event(ctx):\n    open('a.txt', 'w')\n    return 0",
        ]:
            ok_zh, msg_zh = validate_python_script(bad_code, lang="zh-CN")
            self.assertFalse(ok_zh)
            ok_en, msg_en = validate_python_script(bad_code, lang="en")
            self.assertFalse(ok_en)
            self.assertNotEqual(msg_zh, msg_en)

    def test_script_validation_and_execution_supports_extended_safe_syntax(self):
        script = '''
def on_event(ctx):
    if ctx.event_type == "key_down":
        has_qe = any(k in ctx.active_keys for k in ("Q", "E"))
        qe_cnt = sum(1 for k in ctx.active_keys if k in {"Q", "E"})
        common = ctx.active_keys & {"Q", "E"}
        merged = ({"A"} | {"B"}) ^ {"B"}
        ctx.state["tmp"] = 42
        del ctx.state["tmp"]
        pairs = sorted(ctx.counters.items(), key=lambda x: x[1])
        rev = list(reversed(pairs))
        if has_qe and qe_cnt >= 1 and len(common) >= 1 and "A" in merged and isinstance(rev, list):
            return 2
    return 0
'''
        ok, msg = validate_python_script(script)
        self.assertTrue(ok, msg)

        actions = []
        engine = AutoCounterEngine(
            on_counter_action=lambda cid, act, val: actions.append((cid, act, val)),
            fg_info_provider=lambda: ("Game", "game.exe"),
        )
        item = CounterItem(
            id="c_ext",
            name="扩展语法测试",
            value=0,
            enable_custom_rule_script=True,
            custom_rule_script=script,
        )
        engine.update_counters([item])
        vk_q = KEY_NAMES["Q"]
        engine.process_frame({vk_q}, now=1.0)
        self.assertEqual(actions, [("c_ext", "inc", 2)])

    def test_ai_rule_doc_contains_environment_sandbox_and_multi_window_rules(self):
        doc = get_ai_auto_counter_doc()
        # 多窗独立填写与禁止混写约束
        self.assertIn("每个计数窗独立填写", doc)
        self.assertIn("ctx.state", doc)
        # 沙箱语法限制与预注入
        self.assertIn("import", doc)
        self.assertIn("math", doc)
        self.assertIn("try", doc)
        # 精确按键规范与修饰键说明
        self.assertIn("Esc", doc)
        self.assertIn("Escape", doc)
        self.assertIn("修饰键", doc)
        # 窗口名称优先与禁止编造 ID
        self.assertIn("窗口名称", doc)
        self.assertIn("严禁", doc)

    def test_script_execution_and_history_with_active_keys_and_empty_sequence(self):
        history = ScriptHistoryManager()
        now = 100.0
        self.assertFalse(history.match_sequence([], now, 2.0))
        history.record_key_down("F", now)
        history.record_key_down("F", now + 0.5)
        history.record_key_down("F", now + 1.0)

        vk_f = KEY_NAMES["F"]
        ctx = ScriptContext(
            event_type="key_down",
            key="F",
            active_vks={vk_f},
            vk_to_name={vk_f: "F"},
            current_value=10,
            window_title="Game",
            process_name="game.exe",
            state_dict={},
            history_manager=history,
        )
        ctx.now = now + 1.1

        self.assertIn("F", ctx.active_keys)
        self.assertEqual(ctx.pressed_count("F", 2.0), 3)
        self.assertFalse(ctx.in_cooldown("test"))
        ctx.start_cooldown(5.0, "test")
        self.assertTrue(ctx.in_cooldown("test"))

    def test_engine_basic_rules_rapid_long_sequence_timer_and_cooldown(self):
        actions = []
        engine = AutoCounterEngine(
            on_counter_action=lambda cid, act, val: actions.append((cid, act, val)),
            fg_info_provider=lambda: ("Elden Ring", "eldenring.exe"),
        )
        item = CounterItem(
            id="c1",
            name="测试",
            value=0,
            enable_auto_count=True,
            auto_rules=[
                AutoCounterRule(
                    id="r_rapid",
                    name="连按F加2",
                    enabled=True,
                    trigger_type="rapid_press",
                    target_key="F",
                    press_count=3,
                    time_window=2.0,
                    action_type="inc",
                    action_value=2,
                    cooldown=3.0,
                ).to_dict(),
                AutoCounterRule(
                    id="r_long",
                    name="长按E减1",
                    enabled=True,
                    trigger_type="long_press",
                    target_key="E",
                    long_press_duration=1.0,
                    action_type="dec",
                    action_value=1,
                    cooldown=2.0,
                ).to_dict(),
                AutoCounterRule(
                    id="r_seq",
                    name="QER连招加5",
                    enabled=True,
                    trigger_type="sequence",
                    sequence_keys=["Q", "E", "R"],
                    time_window=2.0,
                    action_type="inc",
                    action_value=5,
                    cooldown=3.0,
                ).to_dict(),
                AutoCounterRule(
                    id="r_timer",
                    name="定时加1",
                    enabled=True,
                    trigger_type="timer",
                    timer_interval=5.0,
                    action_type="inc",
                    action_value=1,
                    cooldown=0.0,
                ).to_dict(),
            ],
        )
        engine.update_counters([item])

        vk_f = KEY_NAMES["F"]
        vk_e = KEY_NAMES["E"]
        vk_q = KEY_NAMES["Q"]
        vk_r = KEY_NAMES["R"]

        # 1. Rapid press F 3 times within 2s -> triggers ("c1", "inc", 2)
        engine.process_frame({vk_f}, now=10.0)
        engine.process_frame(set(), now=10.1)
        engine.process_frame({vk_f}, now=10.3)
        engine.process_frame(set(), now=10.4)
        engine.process_frame({vk_f}, now=10.6)
        engine.process_frame(set(), now=10.7)
        self.assertIn(("c1", "inc", 2), actions)
        actions.clear()

        # Immediate 3 more presses during 3.0s cooldown -> must NOT trigger
        for idx in range(3):
            t = 11.0 + idx * 0.2
            engine.process_frame({vk_f}, now=t)
            engine.process_frame(set(), now=t + 0.05)
        self.assertNotIn(("c1", "inc", 2), actions)

        # 2. Long press E for >= 1.0s -> triggers ("c1", "dec", 1) once per hold
        engine.process_frame({vk_e}, now=20.0)
        engine.process_frame({vk_e}, now=20.5)
        self.assertNotIn(("c1", "dec", 1), actions)
        engine.process_frame({vk_e}, now=21.1)
        self.assertEqual(actions.count(("c1", "dec", 1)), 1)
        # Continuing to hold E does not re-trigger until released
        engine.process_frame({vk_e}, now=23.5)
        self.assertEqual(actions.count(("c1", "dec", 1)), 1)
        engine.process_frame(set(), now=23.6)
        actions.clear()

        # 3. Sequence Q -> E -> R -> triggers ("c1", "inc", 5)
        engine.process_frame({vk_q}, now=30.0)
        engine.process_frame(set(), now=30.1)
        engine.process_frame({vk_e}, now=30.3)
        engine.process_frame(set(), now=30.4)
        engine.process_frame({vk_r}, now=30.6)
        engine.process_frame(set(), now=30.7)
        self.assertIn(("c1", "inc", 5), actions)
        actions.clear()

        # 4. Timer rule triggers after 5.0s elapsed
        engine.process_frame(set(), now=40.0)
        self.assertIn(("c1", "inc", 1), actions)

    def test_engine_custom_python_script_execution_and_window_filter(self):
        actions = []
        fg_state = ["Notepad", "notepad.exe"]
        engine = AutoCounterEngine(
            on_counter_action=lambda cid, act, val: actions.append((cid, act, val)),
            fg_info_provider=lambda: (fg_state[0], fg_state[1]),
        )
        script = '''
def on_event(ctx):
    if "game.exe" not in ctx.process_name.lower():
        return 0
    if ctx.event_type == "key_down" and ctx.key == "A":
        ctx.state["hits"] = ctx.state.get("hits", 0) + 1
        if ctx.state["hits"] >= 2:
            ctx.state["hits"] = 0
            return 3
    return 0
'''
        item = CounterItem(
            id="c2",
            name="脚本计数",
            value=0,
            enable_custom_rule_script=True,
            custom_rule_script=script,
        )
        engine.update_counters([item])

        vk_a = KEY_NAMES["A"]
        # While in notepad.exe -> should not trigger
        engine.process_frame({vk_a}, now=1.0)
        engine.process_frame(set(), now=1.1)
        engine.process_frame({vk_a}, now=1.2)
        engine.process_frame(set(), now=1.3)
        self.assertEqual(actions, [])

        # Switch foreground to game.exe -> 2 presses of A triggers +3
        fg_state[0], fg_state[1] = "My Game", "Game.exe"
        engine.process_frame({vk_a}, now=2.0)
        engine.process_frame(set(), now=2.1)
        engine.process_frame({vk_a}, now=2.2)
        engine.process_frame(set(), now=2.3)
        self.assertEqual(actions, [("c2", "inc", 3)])

    def test_engine_counter_link_accumulates_inc_dec_reach_and_prevents_cycles(self):
        actions = []
        engine = AutoCounterEngine(
            on_counter_action=lambda cid, act, val: actions.append((cid, act, val)),
            fg_info_provider=lambda: ("Game", "game.exe"),
        )
        c1 = CounterItem(id="c1", name="计数器1", value=0)
        c2 = CounterItem(
            id="c2",
            name="计数器2",
            value=0,
            enable_auto_count=True,
            auto_rules=[
                AutoCounterRule(
                    id="r_link_inc",
                    name="计数器1每加10则本计数加1",
                    enabled=True,
                    trigger_type="counter_link",
                    source_counter_id="c1",
                    link_condition="inc_by",
                    link_threshold=10,
                    action_type="inc",
                    action_value=1,
                    cooldown=0.0,
                ).to_dict(),
                AutoCounterRule(
                    id="r_link_reach",
                    name="计数器1达到25则加5",
                    enabled=True,
                    trigger_type="counter_link",
                    source_counter_id="c1",
                    link_condition="reach_gte",
                    link_threshold=25,
                    action_type="inc",
                    action_value=5,
                    cooldown=0.0,
                ).to_dict(),
            ],
        )
        engine.update_counters([c1, c2])

        # 逐步增加 9 次 +1，尚未满 10 -> 不触发
        for v in range(1, 10):
            engine.notify_value_change("c1", v - 1, v, now=float(v))
        self.assertEqual(actions, [])

        # 第 10 次 +1 -> 累计满 10，触发 c2 +1
        engine.notify_value_change("c1", 9, 10, now=10.0)
        self.assertEqual(actions, [("c2", "inc", 1)])
        actions.clear()

        # 一次从 10 跳到 35 (+25) -> 应触发 2 次 inc_by(余5) 且 reach_gte(25) 触发 1 次
        engine.notify_value_change("c1", 10, 35, now=11.0)
        self.assertEqual(actions.count(("c2", "inc", 1)), 2)
        self.assertEqual(actions.count(("c2", "inc", 5)), 1)
        actions.clear()

        # 再加 5（从 35 到 40），余数 5 + 5 = 10 -> 再触发 1 次 inc_by，但不重复触发 reach_gte
        engine.notify_value_change("c1", 35, 40, now=12.0)
        self.assertEqual(actions, [("c2", "inc", 1)])
        actions.clear()

        # 循环深度保护：depth >= 8 时不再继续触发
        engine.notify_value_change("c1", 40, 50, now=13.0, depth=8)
        self.assertEqual(actions, [])

    def test_engine_custom_script_counter_change_event_and_cross_counter_control(self):
        actions = []
        engine = AutoCounterEngine(
            on_counter_action=lambda cid, act, val: actions.append((cid, act, val)),
            fg_info_provider=lambda: ("Game", "game.exe"),
        )
        # c1 产生变化，c2 监听 c1 并跨窗控制 c3
        c1 = CounterItem(id="c1", name="击杀统计", value=0)
        script = '''
def on_event(ctx):
    if ctx.event_type == "counter_change":
        if ctx.source_name == "击杀统计" and ctx.source_delta > 0:
            ctx.add(1)
            ctx.set_counter("倒计时", 60)
            ctx.add_counter("c1", 2)
    return 0
'''
        c2 = CounterItem(
            id="c2",
            name="连击",
            value=0,
            enable_custom_rule_script=True,
            custom_rule_script=script,
        )
        c3 = CounterItem(id="c3", name="倒计时", value=0)
        engine.update_counters([c1, c2, c3])

        # c1 由 0 变到 5 (+5)
        engine.notify_value_change("c1", 0, 5, now=10.0)
        # 期待：c2 增加 1, c3 被 set_counter 设为 60, c1 被 add_counter 增加 2
        self.assertIn(("c2", "inc", 1), actions)
        self.assertIn(("c3", "set", 60), actions)
        self.assertIn(("c1", "inc", 2), actions)

    def test_ai_rule_doc_contains_cross_counter_linkage(self):
        doc = get_ai_auto_counter_doc()
        self.assertIn("counter_change", doc)
        self.assertIn("ctx.source_name", doc)
        self.assertIn("ctx.source_delta", doc)
        self.assertIn("ctx.add_counter", doc)
        self.assertIn("ctx.set_counter", doc)
        self.assertIn("多计数窗联动", doc)

    def test_countdown_preset_cancel_with_esc_key_name(self):
        actions = []
        engine = AutoCounterEngine(
            on_counter_action=lambda cid, act, val: actions.append((cid, act, val)),
            fg_info_provider=lambda: ("Game", "game.exe"),
        )
        item = CounterItem(
            id="cd1",
            name="倒计时",
            value=0,
            enable_custom_rule_script=True,
            custom_rule_script=PRESET_RULE_SCRIPTS["倒计时"],
        )
        engine.update_counters([item])

        vk_f1 = KEY_NAMES["F1"]
        vk_esc = KEY_NAMES["ESC"]
        # 按 F1 启动 60 秒倒计时
        engine.process_frame({vk_f1}, now=10.0)
        engine.process_frame(set(), now=10.1)
        self.assertIn(("cd1", "set", 60), actions)
        actions.clear()

        # 按 Esc 应能立即取消并归 0
        engine.process_frame({vk_esc}, now=12.0)
        engine.process_frame(set(), now=12.1)
        self.assertIn(("cd1", "set", 0), actions)

    def test_long_press_release_during_cooldown_clears_fired_state(self):
        actions = []
        engine = AutoCounterEngine(
            on_counter_action=lambda cid, act, val: actions.append((cid, act, val)),
            fg_info_provider=lambda: ("Game", "game.exe"),
        )
        item = CounterItem(
            id="c_lp",
            name="长按测试",
            value=0,
            enable_auto_count=True,
            auto_rules=[
                AutoCounterRule(
                    id="r_lp",
                    name="长按E",
                    enabled=True,
                    trigger_type="long_press",
                    target_key="E",
                    long_press_duration=0.5,
                    action_type="inc",
                    action_value=1,
                    cooldown=2.0,
                ).to_dict()
            ],
        )
        engine.update_counters([item])
        vk_e = KEY_NAMES["E"]

        # 按住 E 达 0.6s -> 触发 1 次并进入 2.0s 冷却
        engine.process_frame({vk_e}, now=10.0)
        engine.process_frame({vk_e}, now=10.6)
        self.assertEqual(actions, [("c_lp", "inc", 1)])
        actions.clear()

        # 在冷却期内松开 E（now=10.8 < 12.6），record_key_up 应能清除 long_press_fired
        engine.process_frame(set(), now=10.8)
        # 冷却结束后再次按住 E 达 0.6s -> 应正常再次触发
        engine.process_frame({vk_e}, now=13.0)
        engine.process_frame({vk_e}, now=13.6)
        self.assertEqual(actions, [("c_lp", "inc", 1)])


if __name__ == "__main__":
    unittest.main()
