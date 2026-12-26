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
from ab.org.allbinary.media.graphics.geography.map.GeographicMapInterface import GeographicMapInterface


# Java interface
@java_inherited_overloads
class RaceTrackGeographicMapInterface(GeographicMapInterface):
    

    def getRaceTrackInfo(self):
        raise NotImplementedError()
    

    @java_hints(aRaceTrackInfo="RaceTrackInfo")
    def setRaceTrackInfo(self, aRaceTrackInfo):
        raise NotImplementedError()
    

    def getRaceTrackData(self):
        raise NotImplementedError()
    

    @java_hints(raceTrackData="RaceTrackData")
    def setRaceTrackData(self, raceTrackData):
        raise NotImplementedError()


