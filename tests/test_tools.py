"""工具权限系统测试"""

import pytest
from mini_claude.tools import check_permission, is_dangerous


class TestDangerousCommands:
    def test_rm_is_dangerous(self):
        assert is_dangerous("rm -rf /") is True

    def test_sudo_is_dangerous(self):
        assert is_dangerous("sudo apt install") is True

    def test_git_push_is_dangerous(self):
        assert is_dangerous("git push origin main") is True

    def test_ls_is_safe(self):
        assert is_dangerous("ls -la") is False

    def test_python_is_safe(self):
        assert is_dangerous("python script.py") is False

    def test_windows_del_is_dangerous(self):
        assert is_dangerous("del file.txt") is True

    def test_windows_rmdir_is_dangerous(self):
        assert is_dangerous("rmdir /s folder") is True


class TestCheckPermission:
    def test_read_tools_always_allowed(self):
        for tool in ["read_file", "list_files", "grep_search"]:
            perm = check_permission(tool, {}, mode="default")
            assert perm["action"] == "allow"

    def test_bypass_permissions_allows_all(self):
        perm = check_permission("run_shell", {"command": "rm -rf /"}, mode="bypassPermissions")
        assert perm["action"] == "allow"

    def test_plan_mode_blocks_edits(self):
        perm = check_permission("write_file", {"file_path": "test.py"}, mode="plan")
        assert perm["action"] == "deny"

    def test_plan_mode_blocks_shell(self):
        perm = check_permission("run_shell", {"command": "echo hi"}, mode="plan")
        assert perm["action"] == "deny"

    def test_plan_mode_allows_reads(self):
        perm = check_permission("read_file", {"file_path": "test.py"}, mode="plan")
        assert perm["action"] == "allow"

    def test_accept_edits_allows_write(self):
        perm = check_permission("write_file", {"file_path": "test.py"}, mode="acceptEdits")
        assert perm["action"] == "allow"

    def test_dangerous_command_needs_confirm(self):
        perm = check_permission("run_shell", {"command": "rm file.txt"}, mode="default")
        assert perm["action"] == "confirm"

    def test_dont_ask_denies_confirm(self):
        perm = check_permission("run_shell", {"command": "rm file.txt"}, mode="dontAsk")
        assert perm["action"] == "deny"
