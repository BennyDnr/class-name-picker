import json
import logging
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlparse
from urllib.request import Request, urlopen


logger = logging.getLogger(__name__)


class SupabaseJSONStore:
  def __init__(self, project_url: str, service_role_key: str, timeout: int = 15) -> None:
    parsed_url = urlparse(project_url)
    if parsed_url.scheme != "https" or not parsed_url.netloc:
      raise ValueError("Supabase project URL must be a valid HTTPS URL.")
    if not service_role_key.strip():
      raise ValueError("Supabase service role key must not be empty.")

    self.api_url = f"{project_url.rstrip('/')}/rest/v1/app_state"
    self.service_role_key = service_role_key
    self.timeout = timeout

  def load(self, storage_key: str) -> object | None:
    query = urlencode({"storage_key": f"eq.{storage_key}", "select": "payload"})
    request = self._request("GET", f"{self.api_url}?{query}")
    response = self._send(request)
    if not isinstance(response, list):
      raise RuntimeError("Supabase returned an unexpected response while loading data.")
    if not response:
      return None
    if len(response) != 1 or not isinstance(response[0], dict) or "payload" not in response[0]:
      raise RuntimeError("Supabase returned an invalid stored-data record.")
    return response[0]["payload"]

  def save(self, storage_key: str, payload: object) -> None:
    request = self._request(
        "POST",
        f"{self.api_url}?on_conflict=storage_key",
        body=json.dumps(
            {"storage_key": storage_key, "payload": payload},
            ensure_ascii=False,
        ).encode("utf-8"),
    )
    request.add_header("Prefer", "resolution=merge-duplicates,return=minimal")
    try:
      self._send(request)
    except RuntimeError:
      logger.error("Supabase save failed for storage key %s", storage_key)
      raise
    logger.info("Supabase save succeeded for storage key %s", storage_key)

  def _request(self, method: str, url: str, body: bytes | None = None) -> Request:
    request = Request(url, data=body, method=method)
    request.add_header("apikey", self.service_role_key)
    request.add_header("Authorization", f"Bearer {self.service_role_key}")
    request.add_header("Accept", "application/json")
    if body is not None:
      request.add_header("Content-Type", "application/json")
    return request

  def _send(self, request: Request) -> object:
    try:
      with urlopen(request, timeout=self.timeout) as response:
        raw_response = response.read()
    except HTTPError as error:
      detail = error.read().decode("utf-8", errors="replace").strip()
      raise RuntimeError(
          f"Supabase request failed with HTTP {error.code}: {detail or error.reason}"
      ) from error
    except URLError as error:
      raise RuntimeError(f"Could not connect to Supabase: {error.reason}") from error

    if not raw_response:
      return None
    try:
      return json.loads(raw_response)
    except json.JSONDecodeError as error:
      raise RuntimeError("Supabase returned invalid JSON.") from error
