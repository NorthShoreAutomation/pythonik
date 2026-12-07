from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.interpretation_kind import InterpretationKind
from ..models.modality import Modality
from ..models.ranking_unit import RankingUnit
from ..models.result_order import ResultOrder
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.response_filter_output import ResponseFilterOutput
    from ..models.response_scoring import ResponseScoring
    from ..models.response_source import ResponseSource


T = TypeVar("T", bound="ResponseFilters")


@_attrs_define
class ResponseFilters:
    """The query behind these results, editable and sent back whole as ``replay``.

    The lists may overlap (a demoted facet is ``applied`` as ``SCORING`` and
    ``relaxed``):

    - ``applied`` built the answering query; ``role`` says whether each excluded;
    - ``relaxed`` were enforced by an earlier round and found too narrow;
    - ``rejected`` could not be honoured.

    A filter not honoured is never reported as applied. A multi-round answer
    reports its last round.

        Attributes:
            applied (list[ResponseFilterOutput] | None | Unset):
            exact_text (bool | None | Unset):  Default: True.
            interpretation (InterpretationKind | None | Unset):
            meaning_led (bool | None | Unset):  Default: False.
            modalities (list[Modality] | None | Unset):
            order (None | ResultOrder | Unset):
            query (None | str | Unset):
            ranking_unit (None | RankingUnit | Unset):
            reinterpret (bool | None | Unset):  Default: False.
            rejected (list[ResponseFilterOutput] | None | Unset):
            relaxed (list[ResponseFilterOutput] | None | Unset):
            result_unit (None | RankingUnit | Unset):
            scoring (None | ResponseScoring | Unset):
            search_id (None | str | Unset):
            shortcut_round (int | None | Unset):
            sources (list[ResponseSource] | None | Unset):
            version (int | None | Unset):  Default: 1.
    """

    applied: list[ResponseFilterOutput] | None | Unset = UNSET
    exact_text: bool | None | Unset = True
    interpretation: InterpretationKind | None | Unset = UNSET
    meaning_led: bool | None | Unset = False
    modalities: list[Modality] | None | Unset = UNSET
    order: None | ResultOrder | Unset = UNSET
    query: None | str | Unset = UNSET
    ranking_unit: None | RankingUnit | Unset = UNSET
    reinterpret: bool | None | Unset = False
    rejected: list[ResponseFilterOutput] | None | Unset = UNSET
    relaxed: list[ResponseFilterOutput] | None | Unset = UNSET
    result_unit: None | RankingUnit | Unset = UNSET
    scoring: None | ResponseScoring | Unset = UNSET
    search_id: None | str | Unset = UNSET
    shortcut_round: int | None | Unset = UNSET
    sources: list[ResponseSource] | None | Unset = UNSET
    version: int | None | Unset = 1
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.response_scoring import ResponseScoring

        applied: list[dict[str, Any]] | None | Unset
        if isinstance(self.applied, Unset):
            applied = UNSET
        elif isinstance(self.applied, list):
            applied = []
            for applied_type_0_item_data in self.applied:
                applied_type_0_item = applied_type_0_item_data.to_dict()
                applied.append(applied_type_0_item)

        else:
            applied = self.applied

        exact_text: bool | None | Unset
        if isinstance(self.exact_text, Unset):
            exact_text = UNSET
        else:
            exact_text = self.exact_text

        interpretation: None | str | Unset
        if isinstance(self.interpretation, Unset):
            interpretation = UNSET
        elif isinstance(self.interpretation, InterpretationKind):
            interpretation = self.interpretation.value
        else:
            interpretation = self.interpretation

        meaning_led: bool | None | Unset
        if isinstance(self.meaning_led, Unset):
            meaning_led = UNSET
        else:
            meaning_led = self.meaning_led

        modalities: list[str] | None | Unset
        if isinstance(self.modalities, Unset):
            modalities = UNSET
        elif isinstance(self.modalities, list):
            modalities = []
            for modalities_type_0_item_data in self.modalities:
                modalities_type_0_item = modalities_type_0_item_data.value
                modalities.append(modalities_type_0_item)

        else:
            modalities = self.modalities

        order: None | str | Unset
        if isinstance(self.order, Unset):
            order = UNSET
        elif isinstance(self.order, ResultOrder):
            order = self.order.value
        else:
            order = self.order

        query: None | str | Unset
        if isinstance(self.query, Unset):
            query = UNSET
        else:
            query = self.query

        ranking_unit: None | str | Unset
        if isinstance(self.ranking_unit, Unset):
            ranking_unit = UNSET
        elif isinstance(self.ranking_unit, RankingUnit):
            ranking_unit = self.ranking_unit.value
        else:
            ranking_unit = self.ranking_unit

        reinterpret: bool | None | Unset
        if isinstance(self.reinterpret, Unset):
            reinterpret = UNSET
        else:
            reinterpret = self.reinterpret

        rejected: list[dict[str, Any]] | None | Unset
        if isinstance(self.rejected, Unset):
            rejected = UNSET
        elif isinstance(self.rejected, list):
            rejected = []
            for rejected_type_0_item_data in self.rejected:
                rejected_type_0_item = rejected_type_0_item_data.to_dict()
                rejected.append(rejected_type_0_item)

        else:
            rejected = self.rejected

        relaxed: list[dict[str, Any]] | None | Unset
        if isinstance(self.relaxed, Unset):
            relaxed = UNSET
        elif isinstance(self.relaxed, list):
            relaxed = []
            for relaxed_type_0_item_data in self.relaxed:
                relaxed_type_0_item = relaxed_type_0_item_data.to_dict()
                relaxed.append(relaxed_type_0_item)

        else:
            relaxed = self.relaxed

        result_unit: None | str | Unset
        if isinstance(self.result_unit, Unset):
            result_unit = UNSET
        elif isinstance(self.result_unit, RankingUnit):
            result_unit = self.result_unit.value
        else:
            result_unit = self.result_unit

        scoring: dict[str, Any] | None | Unset
        if isinstance(self.scoring, Unset):
            scoring = UNSET
        elif isinstance(self.scoring, ResponseScoring):
            scoring = self.scoring.to_dict()
        else:
            scoring = self.scoring

        search_id: None | str | Unset
        if isinstance(self.search_id, Unset):
            search_id = UNSET
        else:
            search_id = self.search_id

        shortcut_round: int | None | Unset
        if isinstance(self.shortcut_round, Unset):
            shortcut_round = UNSET
        else:
            shortcut_round = self.shortcut_round

        sources: list[dict[str, Any]] | None | Unset
        if isinstance(self.sources, Unset):
            sources = UNSET
        elif isinstance(self.sources, list):
            sources = []
            for sources_type_0_item_data in self.sources:
                sources_type_0_item = sources_type_0_item_data.to_dict()
                sources.append(sources_type_0_item)

        else:
            sources = self.sources

        version: int | None | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if applied is not UNSET:
            field_dict["applied"] = applied
        if exact_text is not UNSET:
            field_dict["exact_text"] = exact_text
        if interpretation is not UNSET:
            field_dict["interpretation"] = interpretation
        if meaning_led is not UNSET:
            field_dict["meaning_led"] = meaning_led
        if modalities is not UNSET:
            field_dict["modalities"] = modalities
        if order is not UNSET:
            field_dict["order"] = order
        if query is not UNSET:
            field_dict["query"] = query
        if ranking_unit is not UNSET:
            field_dict["ranking_unit"] = ranking_unit
        if reinterpret is not UNSET:
            field_dict["reinterpret"] = reinterpret
        if rejected is not UNSET:
            field_dict["rejected"] = rejected
        if relaxed is not UNSET:
            field_dict["relaxed"] = relaxed
        if result_unit is not UNSET:
            field_dict["result_unit"] = result_unit
        if scoring is not UNSET:
            field_dict["scoring"] = scoring
        if search_id is not UNSET:
            field_dict["search_id"] = search_id
        if shortcut_round is not UNSET:
            field_dict["shortcut_round"] = shortcut_round
        if sources is not UNSET:
            field_dict["sources"] = sources
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.response_filter_output import ResponseFilterOutput
        from ..models.response_scoring import ResponseScoring
        from ..models.response_source import ResponseSource

        d = dict(src_dict)

        def _parse_applied(data: object) -> list[ResponseFilterOutput] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                applied_type_0 = []
                _applied_type_0 = data
                for applied_type_0_item_data in _applied_type_0:
                    applied_type_0_item = ResponseFilterOutput.from_dict(
                        applied_type_0_item_data
                    )

                    applied_type_0.append(applied_type_0_item)

                return applied_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ResponseFilterOutput] | None | Unset, data)

        applied = _parse_applied(d.pop("applied", UNSET))

        def _parse_exact_text(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        exact_text = _parse_exact_text(d.pop("exact_text", UNSET))

        def _parse_interpretation(data: object) -> InterpretationKind | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                interpretation_type_1 = InterpretationKind(data)

                return interpretation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(InterpretationKind | None | Unset, data)

        interpretation = _parse_interpretation(d.pop("interpretation", UNSET))

        def _parse_meaning_led(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        meaning_led = _parse_meaning_led(d.pop("meaning_led", UNSET))

        def _parse_modalities(data: object) -> list[Modality] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                modalities_type_0 = []
                _modalities_type_0 = data
                for modalities_type_0_item_data in _modalities_type_0:
                    modalities_type_0_item = Modality(modalities_type_0_item_data)

                    modalities_type_0.append(modalities_type_0_item)

                return modalities_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Modality] | None | Unset, data)

        modalities = _parse_modalities(d.pop("modalities", UNSET))

        def _parse_order(data: object) -> None | ResultOrder | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                order_type_1 = ResultOrder(data)

                return order_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ResultOrder | Unset, data)

        order = _parse_order(d.pop("order", UNSET))

        def _parse_query(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        query = _parse_query(d.pop("query", UNSET))

        def _parse_ranking_unit(data: object) -> None | RankingUnit | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ranking_unit_type_1 = RankingUnit(data)

                return ranking_unit_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RankingUnit | Unset, data)

        ranking_unit = _parse_ranking_unit(d.pop("ranking_unit", UNSET))

        def _parse_reinterpret(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        reinterpret = _parse_reinterpret(d.pop("reinterpret", UNSET))

        def _parse_rejected(data: object) -> list[ResponseFilterOutput] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rejected_type_0 = []
                _rejected_type_0 = data
                for rejected_type_0_item_data in _rejected_type_0:
                    rejected_type_0_item = ResponseFilterOutput.from_dict(
                        rejected_type_0_item_data
                    )

                    rejected_type_0.append(rejected_type_0_item)

                return rejected_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ResponseFilterOutput] | None | Unset, data)

        rejected = _parse_rejected(d.pop("rejected", UNSET))

        def _parse_relaxed(data: object) -> list[ResponseFilterOutput] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                relaxed_type_0 = []
                _relaxed_type_0 = data
                for relaxed_type_0_item_data in _relaxed_type_0:
                    relaxed_type_0_item = ResponseFilterOutput.from_dict(
                        relaxed_type_0_item_data
                    )

                    relaxed_type_0.append(relaxed_type_0_item)

                return relaxed_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ResponseFilterOutput] | None | Unset, data)

        relaxed = _parse_relaxed(d.pop("relaxed", UNSET))

        def _parse_result_unit(data: object) -> None | RankingUnit | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                result_unit_type_1 = RankingUnit(data)

                return result_unit_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RankingUnit | Unset, data)

        result_unit = _parse_result_unit(d.pop("result_unit", UNSET))

        def _parse_scoring(data: object) -> None | ResponseScoring | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                scoring_type_1 = ResponseScoring.from_dict(data)

                return scoring_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ResponseScoring | Unset, data)

        scoring = _parse_scoring(d.pop("scoring", UNSET))

        def _parse_search_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        search_id = _parse_search_id(d.pop("search_id", UNSET))

        def _parse_shortcut_round(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        shortcut_round = _parse_shortcut_round(d.pop("shortcut_round", UNSET))

        def _parse_sources(data: object) -> list[ResponseSource] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sources_type_0 = []
                _sources_type_0 = data
                for sources_type_0_item_data in _sources_type_0:
                    sources_type_0_item = ResponseSource.from_dict(
                        sources_type_0_item_data
                    )

                    sources_type_0.append(sources_type_0_item)

                return sources_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ResponseSource] | None | Unset, data)

        sources = _parse_sources(d.pop("sources", UNSET))

        def _parse_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        version = _parse_version(d.pop("version", UNSET))

        response_filters = cls(
            applied=applied,
            exact_text=exact_text,
            interpretation=interpretation,
            meaning_led=meaning_led,
            modalities=modalities,
            order=order,
            query=query,
            ranking_unit=ranking_unit,
            reinterpret=reinterpret,
            rejected=rejected,
            relaxed=relaxed,
            result_unit=result_unit,
            scoring=scoring,
            search_id=search_id,
            shortcut_round=shortcut_round,
            sources=sources,
            version=version,
        )

        response_filters.additional_properties = d
        return response_filters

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
