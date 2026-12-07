from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SystemDomainWildmokaConfigPublicSchema")


@_attrs_define
class SystemDomainWildmokaConfigPublicSchema:
    """
    Attributes:
        api_base_url (None | str | Unset): Wildmoka API endpoint URL
        features (list[str] | None | Unset):
        issuer (None | str | Unset): JWT issuer to use for authentication
        secret_key (None | str | Unset): JWT secret key to use for authentication
        ui_base_url (None | str | Unset): Wildmoka UI endpoint URL
    """

    api_base_url: None | str | Unset = UNSET
    features: list[str] | None | Unset = UNSET
    issuer: None | str | Unset = UNSET
    secret_key: None | str | Unset = UNSET
    ui_base_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_base_url: None | str | Unset
        if isinstance(self.api_base_url, Unset):
            api_base_url = UNSET
        else:
            api_base_url = self.api_base_url

        features: list[str] | None | Unset
        if isinstance(self.features, Unset):
            features = UNSET
        elif isinstance(self.features, list):
            features = self.features

        else:
            features = self.features

        issuer: None | str | Unset
        if isinstance(self.issuer, Unset):
            issuer = UNSET
        else:
            issuer = self.issuer

        secret_key: None | str | Unset
        if isinstance(self.secret_key, Unset):
            secret_key = UNSET
        else:
            secret_key = self.secret_key

        ui_base_url: None | str | Unset
        if isinstance(self.ui_base_url, Unset):
            ui_base_url = UNSET
        else:
            ui_base_url = self.ui_base_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if api_base_url is not UNSET:
            field_dict["api_base_url"] = api_base_url
        if features is not UNSET:
            field_dict["features"] = features
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if secret_key is not UNSET:
            field_dict["secret_key"] = secret_key
        if ui_base_url is not UNSET:
            field_dict["ui_base_url"] = ui_base_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_api_base_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_base_url = _parse_api_base_url(d.pop("api_base_url", UNSET))

        def _parse_features(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                features_type_0 = cast(list[str], data)

                return features_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        features = _parse_features(d.pop("features", UNSET))

        def _parse_issuer(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        issuer = _parse_issuer(d.pop("issuer", UNSET))

        def _parse_secret_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        secret_key = _parse_secret_key(d.pop("secret_key", UNSET))

        def _parse_ui_base_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ui_base_url = _parse_ui_base_url(d.pop("ui_base_url", UNSET))

        system_domain_wildmoka_config_public_schema = cls(
            api_base_url=api_base_url,
            features=features,
            issuer=issuer,
            secret_key=secret_key,
            ui_base_url=ui_base_url,
        )

        system_domain_wildmoka_config_public_schema.additional_properties = d
        return system_domain_wildmoka_config_public_schema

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
