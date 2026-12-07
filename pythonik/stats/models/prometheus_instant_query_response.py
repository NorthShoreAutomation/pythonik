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

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.prometheus_matrix_data import PrometheusMatrixData
    from ..models.prometheus_scalar_data import PrometheusScalarData
    from ..models.prometheus_string_data import PrometheusStringData
    from ..models.prometheus_vector_data import PrometheusVectorData


T = TypeVar("T", bound="PrometheusInstantQueryResponse")


@_attrs_define
class PrometheusInstantQueryResponse:
    """
    Attributes:
        data (PrometheusMatrixData | PrometheusScalarData | PrometheusStringData | PrometheusVectorData):
        status (Literal['success']):
        infos (list[str] | None | Unset):
        warnings (list[str] | None | Unset):
    """

    data: (
        PrometheusMatrixData
        | PrometheusScalarData
        | PrometheusStringData
        | PrometheusVectorData
    )
    status: Literal["success"]
    infos: list[str] | None | Unset = UNSET
    warnings: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.prometheus_matrix_data import PrometheusMatrixData
        from ..models.prometheus_scalar_data import PrometheusScalarData
        from ..models.prometheus_vector_data import PrometheusVectorData

        data: dict[str, Any]
        if isinstance(self.data, PrometheusVectorData):
            data = self.data.to_dict()
        elif isinstance(self.data, PrometheusMatrixData):
            data = self.data.to_dict()
        elif isinstance(self.data, PrometheusScalarData):
            data = self.data.to_dict()
        else:
            data = self.data.to_dict()

        status = self.status

        infos: list[str] | None | Unset
        if isinstance(self.infos, Unset):
            infos = UNSET
        elif isinstance(self.infos, list):
            infos = self.infos

        else:
            infos = self.infos

        warnings: list[str] | None | Unset
        if isinstance(self.warnings, Unset):
            warnings = UNSET
        elif isinstance(self.warnings, list):
            warnings = self.warnings

        else:
            warnings = self.warnings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "data": data,
                "status": status,
            }
        )
        if infos is not UNSET:
            field_dict["infos"] = infos
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.prometheus_matrix_data import PrometheusMatrixData
        from ..models.prometheus_scalar_data import PrometheusScalarData
        from ..models.prometheus_string_data import PrometheusStringData
        from ..models.prometheus_vector_data import PrometheusVectorData

        d = dict(src_dict)

        def _parse_data(
            data: object,
        ) -> (
            PrometheusMatrixData
            | PrometheusScalarData
            | PrometheusStringData
            | PrometheusVectorData
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_type_0 = PrometheusVectorData.from_dict(data)

                return data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_type_1 = PrometheusMatrixData.from_dict(data)

                return data_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_type_2 = PrometheusScalarData.from_dict(data)

                return data_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            data_type_3 = PrometheusStringData.from_dict(data)

            return data_type_3

        data = _parse_data(d.pop("data"))

        status = cast(Literal["success"], d.pop("status"))
        if status != "success":
            raise ValueError(f"status must match const 'success', got '{status}'")

        def _parse_infos(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                infos_type_0 = cast(list[str], data)

                return infos_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        infos = _parse_infos(d.pop("infos", UNSET))

        def _parse_warnings(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                warnings_type_0 = cast(list[str], data)

                return warnings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        warnings = _parse_warnings(d.pop("warnings", UNSET))

        prometheus_instant_query_response = cls(
            data=data,
            status=status,
            infos=infos,
            warnings=warnings,
        )

        prometheus_instant_query_response.additional_properties = d
        return prometheus_instant_query_response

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
