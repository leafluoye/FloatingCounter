import unittest
from counter_app.hotkeys import (
    parse_hotkey,
    format_hotkey,
    validate_hotkey_string,
    find_hotkey_conflicts,
    HotkeyTriggerTracker,
    KEY_NAMES,
    VK_CONTROL,
    VK_MENU,
    VK_SHIFT,
    VK_UP,
    VK_0,
    VK_NUMPAD0,
    VK_ADD,
    VK_SUBTRACT,
    VK_MULTIPLY,
    VK_DIVIDE,
)


class TestHotkeys(unittest.TestCase):
    def test_hotkey_parsing_plus_sign_and_invalid(self):
        # 验证 '+' 与 'Ctrl++'（主键盘加号）能正确解析为 VK_OEM_PLUS，而非法热键 'Ctrl+' 能被正确拒绝
        self.assertTrue(validate_hotkey_string("Ctrl++"), "Ctrl++ 应该是合法的热键")
        hk = parse_hotkey("Ctrl++")
        self.assertIsNotNone(hk)
        self.assertTrue(hk.ctrl)
        self.assertEqual(hk.primary_vk, KEY_NAMES["PLUS"])

        self.assertTrue(validate_hotkey_string("+"), "+ 应该是合法的单键热键")
        hk_single = parse_hotkey("+")
        self.assertIsNotNone(hk_single)
        self.assertEqual(hk_single.primary_vk, KEY_NAMES["PLUS"])

        # 缺少主键的非法热键必须拒绝
        self.assertFalse(validate_hotkey_string("Ctrl+"), "Ctrl+ 缺少主键，必须拒绝")
        self.assertIsNone(parse_hotkey("Ctrl+"))
        self.assertFalse(validate_hotkey_string("Alt+"), "Alt+ 缺少主键，必须拒绝")
        self.assertIsNone(parse_hotkey("Alt+"))

    def test_parse_and_format_hotkey(self):
        hotkey = parse_hotkey("ctrl + alt + up")
        self.assertIsNotNone(hotkey)
        self.assertEqual(format_hotkey(hotkey), "Ctrl+Alt+Up")
        self.assertEqual(hotkey.primary_vk, VK_UP)
        self.assertTrue(hotkey.ctrl)
        self.assertTrue(hotkey.alt)
        self.assertFalse(hotkey.shift)
        self.assertFalse(hotkey.win)

    def test_numpad_and_number_compatibility(self):
        h1 = parse_hotkey("Ctrl+Alt+0")
        self.assertIsNotNone(h1)
        self.assertEqual(h1.primary_vk, VK_0)

        h2 = parse_hotkey("Ctrl+Alt+Num0")
        self.assertIsNotNone(h2)
        self.assertEqual(h2.primary_vk, VK_NUMPAD0)

    def test_numpad_operator_keys_parse_and_validate(self):
        for raw, expected_vk, expected_canon in [
            ("Num+", VK_ADD, "Num+"),
            ("Ctrl+Num+", VK_ADD, "Ctrl+Num+"),
            ("Ctrl+Alt+Num-", VK_SUBTRACT, "Ctrl+Alt+Num-"),
            ("Shift+Num*", VK_MULTIPLY, "Shift+Num*"),
            ("Num/", VK_DIVIDE, "Num/"),
        ]:
            self.assertTrue(validate_hotkey_string(raw), f"{raw} should be valid")
            hk = parse_hotkey(raw)
            self.assertIsNotNone(hk, f"{raw} should parse")
            self.assertEqual(hk.primary_vk, expected_vk)
            self.assertEqual(format_hotkey(hk), expected_canon)

    def test_validation_accepts_single_keys_and_mouse_buttons(self):
        # 支持单键 (如 F8, Up, Mouse4) 与组合键 (如 Ctrl+Alt+Up)
        self.assertTrue(validate_hotkey_string("Ctrl+Alt+Up"))
        self.assertTrue(validate_hotkey_string("Shift+F1"))
        self.assertTrue(validate_hotkey_string("F8"))
        self.assertTrue(validate_hotkey_string("Up"))
        self.assertTrue(validate_hotkey_string("Mouse4"))
        self.assertTrue(validate_hotkey_string("Mouse5"))
        self.assertTrue(validate_hotkey_string("MouseMid"))
        self.assertFalse(validate_hotkey_string("Ctrl+Alt"))  # 只有修饰键无主键不行
        self.assertFalse(validate_hotkey_string(""))

    def test_mouse_button_parsing(self):
        h1 = parse_hotkey("Mouse4")
        self.assertIsNotNone(h1)
        self.assertEqual(format_hotkey(h1), "Mouse4")

        h2 = parse_hotkey("Ctrl+Mouse5")
        self.assertIsNotNone(h2)
        self.assertEqual(format_hotkey(h2), "Ctrl+Mouse5")

    def test_strict_modifier_matching(self):
        hotkey = parse_hotkey("Ctrl+Alt+Up")

        # 模拟仅按下 Ctrl+Alt+Up: 匹配
        active_vks = {VK_CONTROL, VK_MENU, VK_UP}
        self.assertTrue(hotkey.matches_pressed_state(active_vks))

        # 按下 Ctrl+Alt+Shift+Up: 不匹配（不能包含未声明的修饰键）
        active_with_shift = {VK_CONTROL, VK_MENU, VK_SHIFT, VK_UP}
        self.assertFalse(hotkey.matches_pressed_state(active_with_shift))

        # 只按下 Ctrl+Up: 不匹配
        self.assertFalse(hotkey.matches_pressed_state({VK_CONTROL, VK_UP}))

    def test_rising_edge_tracker_prevents_hold_repeat(self):
        tracker = HotkeyTriggerTracker()
        hotkey = parse_hotkey("Ctrl+Alt+Up")
        active_vks = {VK_CONTROL, VK_MENU, VK_UP}

        # 第 1 帧：刚按下，上升沿，触发！
        self.assertTrue(tracker.update_and_check(hotkey, active_vks, current_time=1.0))

        # 第 2 帧：持续按住未松开，不触发
        self.assertFalse(tracker.update_and_check(hotkey, active_vks, current_time=1.05))

        # 第 3 帧：持续按住长达 1 秒，依然不触发
        self.assertFalse(tracker.update_and_check(hotkey, active_vks, current_time=2.0))

        # 第 4 帧：松开 Up
        self.assertFalse(tracker.update_and_check(hotkey, {VK_CONTROL, VK_MENU}, current_time=2.1))

        # 第 5 帧：再次按下 Up（且已过微动冷却防抖），再次触发！
        self.assertTrue(tracker.update_and_check(hotkey, active_vks, current_time=2.25))

    def test_hold_repeat_triggers_periodically_when_enabled(self):
        tracker = HotkeyTriggerTracker()
        hotkey = parse_hotkey("Ctrl+Alt+Up")
        active_vks = {VK_CONTROL, VK_MENU, VK_UP}

        # 延迟 0.4s，间隔 0.1s
        # 1. 刚按下，触发第 1 次
        self.assertTrue(tracker.update_and_check(hotkey, active_vks, current_time=10.0, repeat_delay=0.4, repeat_interval=0.1))

        # 2. 按住 0.2s (< 0.4s)，不触发
        self.assertFalse(tracker.update_and_check(hotkey, active_vks, current_time=10.2, repeat_delay=0.4, repeat_interval=0.1))

        # 3. 按住达到 0.4s，触发第 2 次连发！
        self.assertTrue(tracker.update_and_check(hotkey, active_vks, current_time=10.4, repeat_delay=0.4, repeat_interval=0.1))

        # 4. 又过了 0.05s (< 0.1s)，不触发
        self.assertFalse(tracker.update_and_check(hotkey, active_vks, current_time=10.45, repeat_delay=0.4, repeat_interval=0.1))

        # 5. 又过了 0.1s (now=10.5)，触发第 3 次连发！
        self.assertTrue(tracker.update_and_check(hotkey, active_vks, current_time=10.5, repeat_delay=0.4, repeat_interval=0.1))

        # 6. 松开按键
        self.assertFalse(tracker.update_and_check(hotkey, set(), current_time=10.6, repeat_delay=0.4, repeat_interval=0.1))

    def test_find_hotkey_conflicts(self):
        # 检查多窗口或同窗口之间的快捷键冲突
        counters_data = [
            {
                "id": "c1",
                "name": "窗口1",
                "hotkeys": {"inc": "Ctrl+Alt+Up", "dec": "Ctrl+Alt+Down", "reset": "Ctrl+Alt+0"},
            },
            {
                "id": "c2",
                "name": "窗口2",
                "hotkeys": {"inc": "Ctrl+Alt+Up", "dec": "Ctrl+Shift+Down", "reset": ""},
            },
        ]
        conflicts = find_hotkey_conflicts(counters_data, global_hotkey="Ctrl+Alt+L")
        self.assertEqual(len(conflicts), 1)
        self.assertIn("Ctrl+Alt+Up", conflicts[0])


if __name__ == "__main__":
    unittest.main()
