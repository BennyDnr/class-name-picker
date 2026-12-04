import io
import json
import unittest
from urllib.error import HTTPError
from unittest.mock import patch

from supabase_json_store import SupabaseJSONStore


class FakeResponse:
  def __init__(self, body: bytes) -> None:
    self.body = body

  def __enter__(self) -> "FakeResponse":
    return self

  def __exit__(self, *_: object) -> None:
    return None

  def read(self) -> bytes:
    return self.body


class SupabaseJSONStoreTests(unittest.TestCase):
  def setUp(self) -> None:
    self.store = SupabaseJSONStore(
        "https://example.supabase.co",
        "server-secret",
    )

  @patch("supabase_json_store.urlopen")
  def test_load_returns_payload_and_authenticates_request(self, open_url: object) -> None:
    open_url.return_value = FakeResponse(b'[{"payload":[{"Klasse":"8c"}]}]')

    result = self.store.load("students")

    self.assertEqual(result, [{"Klasse": "8c"}])
    request = open_url.call_args.args[0]
    self.assertEqual(request.method, "GET")
    self.assertIn("storage_key=eq.students", request.full_url)
    self.assertEqual(request.get_header("Apikey"), "server-secret")
    self.assertEqual(request.get_header("Authorization"), "Bearer server-secret")

  @patch("supabase_json_store.urlopen")
  def test_load_returns_none_for_missing_record(self, open_url: object) -> None:
    open_url.return_value = FakeResponse(b"[]")

    self.assertIsNone(self.store.load("students"))

  @patch("supabase_json_store.urlopen")
  def test_save_upserts_json_payload(self, open_url: object) -> None:
    open_url.return_value = FakeResponse(b"")
    payload = [{"Name": "Mia", "Klasse": "7a"}]

    with self.assertLogs("supabase_json_store", level="INFO") as logs:
      self.store.save("students", payload)

    self.assertIn("Supabase save succeeded for storage key students", logs.output[0])
    request = open_url.call_args.args[0]
    self.assertEqual(request.method, "POST")
    self.assertIn("on_conflict=storage_key", request.full_url)
    self.assertEqual(
        json.loads(request.data),
        {"storage_key": "students", "payload": payload},
    )
    self.assertEqual(
        request.get_header("Prefer"),
        "resolution=merge-duplicates,return=minimal",
    )

  @patch("supabase_json_store.urlopen")
  def test_http_errors_are_reported(self, open_url: object) -> None:
    open_url.side_effect = HTTPError(
        "https://example.supabase.co/rest/v1/app_state",
        500,
        "database unavailable",
        {},
        io.BytesIO(b"database unavailable"),
    )

    with self.assertRaisesRegex(RuntimeError, "HTTP 500: database unavailable"):
      self.store.load("students")

  def test_rejects_non_https_project_url(self) -> None:
    with self.assertRaises(ValueError):
      SupabaseJSONStore("http://example.supabase.co", "server-secret")


if __name__ == "__main__":
  unittest.main()
