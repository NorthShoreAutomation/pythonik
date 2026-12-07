from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.prometheus_vector_sample_metric import PrometheusVectorSampleMetric


T = TypeVar("T", bound="PrometheusVectorSample")


@_attrs_define
class PrometheusVectorSample:
    """
    Attributes:
        metric (PrometheusVectorSampleMetric):
        value (list[float | str]):
    """

    metric: PrometheusVectorSampleMetric
    value: list[float | str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        metric = self.metric.to_dict()

        value = []
        for value_item_data in self.value:
            value_item: float | str
            value_item = value_item_data
            value.append(value_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "metric": metric,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.prometheus_vector_sample_metric import (
            PrometheusVectorSampleMetric,
        )

        d = dict(src_dict)
        metric = PrometheusVectorSampleMetric.from_dict(d.pop("metric"))

        value = []
        _value = d.pop("value")
        for value_item_data in _value:

            def _parse_value_item(data: object) -> float | str:
                return cast(float | str, data)

            value_item = _parse_value_item(value_item_data)

            value.append(value_item)

        prometheus_vector_sample = cls(
            metric=metric,
            value=value,
        )

        prometheus_vector_sample.additional_properties = d
        return prometheus_vector_sample

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
