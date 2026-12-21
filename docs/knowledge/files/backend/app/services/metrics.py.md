---
type: Source File
title: backend/app/services/metrics.py
description: Emits search, result-click, and Bedrock-call metrics to CloudWatch in production or logs them in test mode, and provides a timer for search latency.
resource: backend/app/services/metrics.py
tags:
- python
- business-logic-service
role: Business logic (service)
language: python
lines: 136
symbols: 9
source_sha256: 51e8a01d415391345f763536a46e2782d7431e9ef42b5192f6feb36a19aaedf4
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Emits search, result-click, and Bedrock-call metrics to CloudWatch in production or logs them in test mode, and provides a timer for search latency.

# Functions and classes

### `emit_search_metric` — function · line 15

```
def emit_search_metric(metric_name: str, value: float=1.0, dimensions: Optional[dict]=None) -> None
```

emit_search_metric(metric_name, value=1.0, dimensions=None) emits a metric under the Fortis/Search namespace, logging it in test mode and otherwise attempting to send it to CloudWatch.

### `emit_search_count` — function · line 64

```
def emit_search_count(query: str, result_count: int) -> None
```

emit_search_count(query, result_count) emits a SearchCount metric indicating whether results were found and, when applicable, a ResultCount metric.

### `emit_search_latency` — function · line 85

```
def emit_search_latency(duration_ms: float) -> None
```

emit_search_latency(duration_ms) emits the search duration as a SearchLatencyMs metric.

### `SearchTimer` — class · line 94

```
class SearchTimer
```

SearchTimer is a context manager that measures the duration of a search operation and emits a latency metric when the operation ends.

#### `SearchTimer.__init__` — method · line 97

```
def __init__(self)
```

SearchTimer.__init__() initializes the timer's start-time and duration fields to None.

#### `SearchTimer.__enter__` — method · line 101

```
def __enter__(self)
```

SearchTimer.__enter__() records the current start time and returns the timer instance.

#### `SearchTimer.__exit__` — method · line 105

```
def __exit__(self, exc_type, exc_val, exc_tb)
```

SearchTimer.__exit__(exc_type, exc_val, exc_tb) calculates and emits elapsed search time when timing has started, then returns False so exceptions are not suppressed.

### `emit_click_metric` — function · line 112

```
def emit_click_metric(entity_type: str) -> None
```

emit_click_metric(entity_type) emits a ResultClick metric with the clicked result's entity type.

### `emit_bedrock_call` — function · line 125

```
def emit_bedrock_call(success: bool) -> None
```

emit_bedrock_call(success) emits a BedrockCall metric indicating whether the call succeeded.

# Dependencies

Libraries: `logging`, `os`, `time`, `typing`

# Related

- [Architecture overview](/architecture.md)
