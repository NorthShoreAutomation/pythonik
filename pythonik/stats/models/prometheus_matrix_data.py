from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.prometheus_matrix_series import PrometheusMatrixSeries


T = TypeVar("T", bound="PrometheusMatrixData")


@_attrs_define
class PrometheusMatrixData:
    """
    Attributes:
        result (list[PrometheusMatrixSeries]):
        result_type (Literal['matrix']):
    """

    result: list[PrometheusMatrixSeries]
    result_type: Literal["matrix"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        result_type = self.result_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "result": result,
                "resultType": result_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.prometheus_matrix_series import PrometheusMatrixSeries

        d = dict(src_dict)
        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = PrometheusMatrixSeries.from_dict(result_item_data)

            result.append(result_item)

        result_type = cast(Literal["matrix"], d.pop("resultType"))
        if result_type != "matrix":
            raise ValueError(
                f"resultType must match const 'matrix', got '{result_type}'"
            )

        prometheus_matrix_data = cls(
            result=result,
            result_type=result_type,
        )

        prometheus_matrix_data.additional_properties = d
        return prometheus_matrix_data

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
