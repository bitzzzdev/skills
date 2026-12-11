import sys
import unittest
from pathlib import Path

from mcp import ClientSession, StdioServerParameters, stdio_client

SERVER = Path(__file__).with_name("server.py")


class SkillsMCPTests(unittest.IsolatedAsyncioTestCase):
    async def test_discovery_and_task_routing_over_stdio(self):
        params = StdioServerParameters(command=sys.executable, args=[str(SERVER)])
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                info = await session.initialize()
                self.assertEqual(info.server_info.name, "shared-skills")
                self.assertIn("load_task_context", info.instructions)
                tools = await session.list_tools()
                self.assertEqual(
            {tool.name for tool in tools.tools},
            {"load_task_context", "read_skill", "get_config", "set_config",
             "watcher_status", "skill_followup"},
        )
                resources = await session.list_resources()
                self.assertEqual(
                    {str(resource.uri) for resource in resources.resources},
                    {"skills://shared/rules", "skills://shared/catalog"},
                )
                rules = await session.read_resource("skills://shared/rules")
                self.assertIn("Cloud tools and CI", rules.contents[0].text)
                skill = await session.read_resource("skills://shared/library/skill-router")
                self.assertIn("name: skill-router", skill.contents[0].text)
                catalog = await session.read_resource("skills://shared/catalog")
                self.assertIn("ci-cd-maximum-testing", catalog.contents[0].text)
                self.assertNotIn("- bitzzdev:", catalog.contents[0].text)
                context = await session.call_tool("load_task_context", {})
                self.assertIn("# Skill catalog", context.content[0].text)
                prompts = await session.list_prompts()
                self.assertEqual([prompt.name for prompt in prompts.prompts], ["apply_skills"])
                prompt = await session.get_prompt("apply_skills", {"task": "Review CI settings"})
                self.assertIn("Review CI settings", prompt.messages[0].content.text)
                reference = await session.call_tool("read_skill", {
                    "name": "human-writing",
                    "relative_path": "references/owner-voice.md",
                })
                self.assertFalse(reference.is_error)
                self.assertIn("first person", reference.content[0].text.lower())
                blocked = await session.call_tool("read_skill", {
                    "name": "skill-router",
                    "relative_path": "../AGENTS.md",
                })
                self.assertTrue(blocked.is_error)
                personal = await session.call_tool("read_skill", {"name": "bitzzdev"})
                self.assertTrue(personal.is_error)

    async def test_personal_catalog_requires_opt_in(self):
        params = StdioServerParameters(command=sys.executable, args=[str(SERVER), "--personal"])
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                catalog = await session.read_resource("skills://shared/catalog")
                self.assertIn("- bitzzdev:", catalog.contents[0].text)
                personal = await session.call_tool("read_skill", {"name": "bitzzdev"})
                self.assertFalse(personal.is_error)
                self.assertIn("name: bitzzdev", personal.content[0].text)
