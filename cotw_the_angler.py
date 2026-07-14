from __future__ import annotations

import functools
from typing import List

from dataclasses import dataclass

from Options import OptionSet

from ..game import Game
from ..game_objective_template import GameObjectiveTemplate

from ..enums import KeymastersKeepGamePlatforms

@dataclass
class COTWAnglerOptions:
    dlc_reserves: COTWDLCReserves

class COTWAngler(Game):
    name = "Call of the Wild: The Angler"
    platform = KeymastersKeepGamePlatforms.PC

    platforms_other = [
        KeymastersKeepGamePlatforms.PS4,
        KeymastersKeepGamePlatforms.PS5,
        KeymastersKeepGamePlatforms.XONE,
        KeymastersKeepGamePlatforms.XSX
    ]

    is_adult_only_or_unrated = False

    options_cls = COTWAnglerOptions

    def option_game_constraint_templates(self) -> List[GameObjectiveTemplate]:
        return []

    def game_objective_templates(self) -> List[GameObjectiveTemplate]:
        return [
            GameObjectiveTemplate(
                label = "Catch a Bronze rank or better FISH",
                data = {
                    "FISH": (self.fish, 1)
                },
                is_time_consuming = False,
                is_difficult = False,
                weight = 8
            ),
            GameObjectiveTemplate(
                label = "Catch a Silver rank or better FISH",
                data = {
                    "FISH": (self.fish, 1)
                },
                is_time_consuming = False,
                is_difficult = False,
                weight = 5
            ),
            GameObjectiveTemplate(
                label = "Catch a Gold rank or better FISH",
                data = {
                    "FISH": (self.fish, 1)
                },
                is_time_consuming = False,
                is_difficult = False,
                weight = 3
            ),
            GameObjectiveTemplate(
                label = "Catch a Diamond rank FISH",
                data = {
                    "FISH": (self.fish, 1)
                },
                is_time_consuming = True,
                is_difficult = False,
                weight = 2
            ),
            GameObjectiveTemplate(
                label = "Catch any legendary fish",
                data = {},
                is_time_consuming = True,
                is_difficult = True,
                weight = 1
            ),
            GameObjectiveTemplate(
                label = "Catch 2 FISH",
                data = {
                    "FISH": (self.fish, 1)
                },
                is_time_consuming = False,
                is_difficult = False,
                weight = 5
            ),
            GameObjectiveTemplate(
                label = "Catch 3 FISH",
                data = {
                    "FISH": (self.fish, 1)
                },
                is_time_consuming = False,
                is_difficult = False,
                weight = 3
            ),
            GameObjectiveTemplate(
                label = "Catch 5 FISH",
                data = {
                    "FISH": (self.fish, 1)
                },
                is_time_consuming = True,
                is_difficult = False,
                weight = 2
            ),
            GameObjectiveTemplate(
                label = "Catch any 3 fish from RESERVE",
                data = {
                    "RESERVE": (self.reserve, 1)
                },
                is_time_consuming = False,
                is_difficult = False,
                weight = 5
            ),
            GameObjectiveTemplate(
                label = "Catch any 5 fish from RESERVE",
                data = {
                    "RESERVE": (self.reserve, 1)
                },
                is_time_consuming = False,
                is_difficult = False,
                weight = 3
            )
        ]
    
    @property
    def include_norway(self) -> bool:
        return "Norway Reserve" in self.archipelago_options.dlc_reserves.value

    @property
    def include_spain(self) -> bool:
        return "Spain Reserve" in self.archipelago_options.dlc_reserves.value

    @property
    def include_africa(self) -> bool:
        return "South Africa Reserve" in self.archipelago_options.dlc_reserves.value

    @property
    def include_japan(self) -> bool:
        return "Japan Reserve" in self.archipelago_options.dlc_reserves.value

    @functools.cached_property
    def golden_reserve_fish(self) -> List[str]:
        return [
            "Black Crappie",
            "Bluegill",
            "Brook Trout",
            "Burbot",
            "Channel Catfish",
            "Cutthroat Trout",
            "Golden Trout",
            "Freshwater Drum",
            "Green Sunfish",
            "Kokanee Salmon",
            "Lake Trout",
            "Largemouth Bass",
            "Mountain Whitefish",
            "Northern Pike",
            "Ohrid Trout",
            "Rainbow Trout",
            "River Carpsucker",
            "Rock Bass",
            "Sauger",
            "Shovelnose Sturgeon",
            "Signal Crayfish",
            "Smallmouth Bass",
            "Tiger Muskie (Muskellunge)",
            "Walleye",
            "White Crappie",
            "Yellow Perch"
        ]

    @functools.cached_property
    def norway_reserve_fish(self) -> List[str]:
        return [
            "Alpine Bullhead",
            "Arctic Char",
            "Asp",
            "Atlantic Salmon",
            "Bream",
            "Brown Trout",
            "Bullhead Catfish",
            "Burbot",
            "Chub",
            "Common Dace",
            "European Bullhead",
            "European Perch",
            "Grayling",
            "Ide",
            "Northern Pike",
            "Roach",
            "Ruffe",
            "Zander"
        ]

    @functools.cached_property
    def spain_reserve_fish(self) -> List[str]:
        return [
            "Andalusian Barbel",
            "Brown Trout",
            "Comizo Barbel",
            "Common Carp",
            "Crucian Carp",
            "European Eel",
            "Largemouth Bass",
            "Mirror Carp",
            "Northern Pike",
            "Pumpkinseed",
            "Roach",
            "Rudd",
            "Tench",
            "Thicklip Mullet",
            "Thinlip Mullet",
            "Wels Catfish",
            "Zander"
        ]

    @functools.cached_property
    def africa_reserve_fish(self) -> List[str]:
        return [
            "African Mottled Eel",
            "African Tigerfish",
            "African Sharptooth Catfish",
            "Blue Kurper",
            "Canary Kurper",
            "Common Carp",
            "Grass Carp",
            "Largemouth Yellowfish",
            "Mirror Carp",
            "Moggel",
            "Purple Labeo",
            "Redbreast Kurper",
            "Rednose Labeo",
            "Smallmouth Yellowfish",
            "Spotted Bass",
            "Smallmouth Bass"
        ]

    @functools.cached_property
    def japan_reserve_fish(self) -> List[str]:
        return [
            "Amur Catfish",
            "Ayu Sweetfish",
            "Brook Trout",
            "Cherry Salmon",
            "Chum Salmon",
            "Dolly Varden Trout",
            "Feral Koi",
            "Japanese Dace",
            "Japanese Eel",
            "Japanese Freshwater Crab",
            "Japanese Smelt",
            "Magoi",
            "Mozambique Tilapia",
            "Northern Snakehead",
            "Pond Loach",
            "Rainbow Trout",
            "Sakhalin Taimen",
            "Sockeye Salmon",
            "White Spotted Char"
        ]

    def fish(self) -> List[str]:
        fish: List[str] = self.golden_reserve_fish[:]

        if self.include_norway:
            fish.extend(self.norway_reserve_fish)

        if self.include_spain:
            fish.extend(self.spain_reserve_fish)

        if self.include_africa:
            fish.extend(self.africa_reserve_fish)

        if self.include_japan:
            fish.extend(self.japan_reserve_fish)

        return sorted(set(fish))
    
    def reserve(self) -> List[str]:
        reserve: List[str] = ["Golden Ridge Reserve"]

        if self.include_norway:
            reserve.extend(["Norway Reserve"])

        if self.include_spain:
            reserve.extend(["Spain Reserve"])

        if self.include_africa:
            reserve.extend(["South Africa Reserve"])

        if self.include_japan:
            reserve.extend(["Japan Reserve"])

        return sorted(reserve)

#Archipelago Options
class COTWDLCReserves(OptionSet):
    """
    Which DLC reserves are owned which challenges can be pulled from.
    Golden Ridge Reserve is always included.
    """

    display_name = "Included Fishing Reserves"

    valid_keys = [
        "Norway Reserve",
        "Spain Reserve",
        "South Africa Reserve",
        "Japan Reserve"
    ]

    default = valid_keys