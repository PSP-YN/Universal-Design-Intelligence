"""In-memory protocol tests for the optional official MCP adapter."""
import asyncio
import importlib.util
import unittest

SDK_AVAILABLE = importlib.util.find_spec("mcp") is not None


@unittest.skipUnless(SDK_AVAILABLE, "optional MCP SDK is not installed in the base environment")
class UdiMcpTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from mcp import Client
        from scripts.udi_mcp import server
        cls.Client = Client
        cls.server = server

    def call(self, name, arguments=None):
        async def run():
            async with self.Client(self.server, raise_exceptions=True) as client:
                return await client.call_tool(name, arguments or {})
        return asyncio.run(run())

    def test_server_exposes_only_read_only_research_tools(self):
        async def run():
            async with self.Client(self.server, raise_exceptions=True) as client:
                names = {tool.name for tool in (await client.list_tools()).tools}
            return names
        self.assertEqual(asyncio.run(run()), {"search_udi_knowledge", "build_udi_context", "list_udi_topics"})

    def test_topic_tool_returns_supported_domains(self):
        result = self.call("list_udi_topics")
        self.assertFalse(result.is_error)
        self.assertIn("visual", result.structured_content["topics"])
        self.assertIn("accessibility", result.structured_content["topics"])

    def test_search_tool_returns_bounded_source_located_results(self):
        result = self.call("search_udi_knowledge", {"query": "typography", "limit": 2})
        self.assertFalse(result.is_error)
        payload = result.structured_content
        self.assertLessEqual(payload["count"], 2)
        self.assertEqual(payload["count"], len(payload["results"]))
        if not payload["index_available"]:
            self.assertEqual(payload["results"], [])
            return
        for item in payload["results"]:
            self.assertTrue(item["source"])
            self.assertTrue(item["locator"])
            self.assertTrue(item["snippet"])

    def test_context_excludes_owner_profile_by_default(self):
        result = self.call("build_udi_context", {"task": "Design a responsive accessible dashboard", "mode": "design"})
        self.assertFalse(result.is_error)
        payload = result.structured_content
        self.assertFalse(payload["owner_profile_included"])
        self.assertIn("context", payload)
        self.assertIn("accessibility", payload["topics"])

    def test_invalid_mode_is_rejected(self):
        result = self.call("build_udi_context", {"task": "Design a dashboard", "mode": "delete"})
        self.assertTrue(result.is_error)

    def test_oversized_query_is_rejected(self):
        result = self.call("search_udi_knowledge", {"query": "x" * 501})
        self.assertTrue(result.is_error)


if __name__ == "__main__":
    unittest.main()
