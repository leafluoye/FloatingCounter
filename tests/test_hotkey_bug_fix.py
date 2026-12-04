import unittest
from counter_app.hotkeys import parse_hotkey, HotkeyTriggerTracker, VK_CONTROL, VK_UP

class TestHotkeyBugFix(unittest.TestCase):
    def test_ctrl_up_does_not_trigger_single_up(self):
        # 验证 Ctrl+Up 触发时，单键 Up 不会被误触发
        ctrl_up = parse_hotkey("Ctrl+Up")
        single_up = parse_hotkey("Up")
        
        tracker = HotkeyTriggerTracker()
        active_vks = {VK_CONTROL, VK_UP}
        
        # 模拟按下 Ctrl+Up
        self.assertTrue(tracker.update_and_check(ctrl_up, active_vks, current_time=1.0))
        # 此时单键 Up 应当被严格隔离或跳过
        self.assertFalse(tracker.update_and_check(single_up, active_vks, current_time=1.0, strict_single=True))

    def test_poller_locks_primary_key_across_frames_when_modifier_released_first(self):
        from counter_app.hotkeys import HotkeyPoller
        poller = HotkeyPoller(poll_interval=0.01)
        triggered = []
        poller.set_bindings([
            ("Up", lambda: triggered.append("Up")),
            ("Ctrl+Up", lambda: triggered.append("Ctrl+Up")),
        ])
        # Frame 1: Ctrl+Up pressed -> triggers Ctrl+Up
        poller._process_frame({VK_CONTROL, VK_UP}, now=1.0)
        self.assertEqual(triggered, ["Ctrl+Up"])
        # Frame 2: still holding Ctrl+Up -> nothing new triggers
        poller._process_frame({VK_CONTROL, VK_UP}, now=1.05)
        self.assertEqual(triggered, ["Ctrl+Up"])
        # Frame 3: user releases Ctrl first while Up is still held -> must NOT trigger single Up!
        poller._process_frame({VK_UP}, now=1.20)
        self.assertEqual(triggered, ["Ctrl+Up"])
        # Frame 4: user releases Up completely
        poller._process_frame(set(), now=1.30)
        # Frame 5: user presses single Up alone -> now single Up triggers
        poller._process_frame({VK_UP}, now=1.50)
        self.assertEqual(triggered, ["Ctrl+Up", "Up"])

if __name__ == "__main__":
    unittest.main()
