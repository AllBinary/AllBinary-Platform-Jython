# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.media.graphics.geography.map.racetrack

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.configuration.feature.GameFeature import GameFeature


@java_inherited_overloads
class RaceTrackGameFeature(GameFeature):
    MINI_MAP = None
    AUTO_FINISH_AI = None
    

    @java_hints(name="str")
    def __init__(self, name):
        super(RaceTrackGameFeature, self).__init__(name)


def _RaceTrackGameFeature_MINI_MAP():
    return RaceTrackGameFeature("Mini Map")

lazy_static(RaceTrackGameFeature, "MINI_MAP", _RaceTrackGameFeature_MINI_MAP)

def _RaceTrackGameFeature_AUTO_FINISH_AI():
    return RaceTrackGameFeature("Auto Finish AI")

lazy_static(RaceTrackGameFeature, "AUTO_FINISH_AI", _RaceTrackGameFeature_AUTO_FINISH_AI)

