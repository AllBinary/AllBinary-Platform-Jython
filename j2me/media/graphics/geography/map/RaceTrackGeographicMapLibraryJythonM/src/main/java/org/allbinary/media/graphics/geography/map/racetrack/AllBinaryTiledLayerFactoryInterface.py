# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.media.graphics.geography.map.racetrack

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class AllBinaryTiledLayerFactoryInterface(object):
    

    # throws Exception
    @java_hints(raceTrackInfo="RaceTrackInfo", raceTrackData="RaceTrackData")
    def getInstance(self, raceTrackInfo, raceTrackData):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(raceTrackData="RaceTrackData")
    def getMiniInstance(self, raceTrackData):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        raise NotImplementedError()
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer


