import logging
import os
import time
from typing import Optional

logger = logging.getLogger(__name__)

# CloudWatch metrics namespace
METRICS_NAMESPACE = "Fortis/Search"

# Track if we're in test mode
_is_test_mode = os.environ.get("TESTING") == "1"


def emit_search_metric(
    metric_name: str,
    value: float = 1.0,
    dimensions: Optional[dict] = None,
) -> None:
    """Emit a CloudWatch metric for search operations.
    
    In production, this would use boto3 to put metric data to CloudWatch.
    In test mode, it logs the metric instead.
    
    Args:
        metric_name: Name of the metric (e.g., 'SearchLatency', 'SearchCount').
        value: Numeric value of the metric.
        dimensions: Optional dict of dimension name -> value pairs.
    """
    if _is_test_mode:
        dim_str = f" dimensions={dimensions}" if dimensions else ""
        logger.debug(f"[METRIC] {METRICS_NAMESPACE}/{metric_name}={value}{dim_str}")
        return
    
    try:
        import boto3
        from botocore.exceptions import BotoCoreError, ClientError
        
        cloudwatch = boto3.client("cloudwatch")
        
        metric_dimensions = []
        if dimensions:
            for name, val in dimensions.items():
                metric_dimensions.append({"Name": name, "Value": str(val)})
        
        cloudwatch.put_metric_data(
            Namespace=METRICS_NAMESPACE,
            MetricData=[
                {
                    "MetricName": metric_name,
                    "Value": value,
                    "Dimensions": metric_dimensions,
                    "Unit": "Count" if metric_name.endswith("Count") else "None",
                }
            ]
        )
        
    except (BotoCoreError, ClientError) as e:
        logger.warning(f"Failed to emit CloudWatch metric: {e}")
    except Exception as e:
        logger.exception(f"Unexpected error emitting metric: {e}")


def emit_search_count(query: str, result_count: int) -> None:
    """Emit metrics for a search operation.
    
    Args:
        query: The search query.
        result_count: Number of results returned.
    """
    emit_search_metric(
        "SearchCount",
        1.0,
        {"HasResults": "true" if result_count > 0 else "false"}
    )
    
    if result_count > 0:
        emit_search_metric(
            "ResultCount",
            float(result_count),
            None
        )


def emit_search_latency(duration_ms: float) -> None:
    """Emit search latency metric.
    
    Args:
        duration_ms: Search duration in milliseconds.
    """
    emit_search_metric("SearchLatencyMs", duration_ms)


class SearchTimer:
    """Context manager to time search operations and emit latency metrics."""
    
    def __init__(self):
        self.start_time: Optional[float] = None
        self.duration_ms: Optional[float] = None
    
    def __enter__(self):
        self.start_time = time.time()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.start_time:
            self.duration_ms = (time.time() - self.start_time) * 1000
            emit_search_latency(self.duration_ms)
        return False


def emit_click_metric(entity_type: str) -> None:
    """Emit a metric for result click.
    
    Args:
        entity_type: Type of entity clicked (doctor, service, etc.).
    """
    emit_search_metric(
        "ResultClick",
        1.0,
        {"EntityType": entity_type}
    )


def emit_bedrock_call(success: bool) -> None:
    """Emit a metric for Bedrock semantic assist call.
    
    Args:
        success: Whether the call succeeded.
    """
    emit_search_metric(
        "BedrockCall",
        1.0,
        {"Success": "true" if success else "false"}
    )
