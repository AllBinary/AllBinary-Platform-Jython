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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.media.graphics.geography.map.racetrack.AllBinaryTiledLayerFactoryInterface import AllBinaryTiledLayerFactoryInterface


class AllBinaryTiledLayerFactory(AllBinaryTiledLayerFactoryInterface):
    

    # throws Exception
    @java_hints(raceTrackInfo="RaceTrackInfo", raceTrackData="RaceTrackData")
    def getInstance(self, raceTrackInfo, raceTrackData):
        from ab.org.allbinary.game.layer.AllBinaryJ2METiledLayer import AllBinaryJ2METiledLayer
        from ab.javax.microedition.lcdui.game.TiledLayer import TiledLayer
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackData import RaceTrackData
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackInfo import RaceTrackInfo
        from ab.org.allbinary.media.graphics.geography.map.racetrack.TiledLayerFactory import TiledLayerFactory
        allbinaryTiledLayer = None
        tiledLayer = TiledLayerFactory().getInstance(raceTrackData)
        allbinaryTiledLayer = AllBinaryJ2METiledLayer(raceTrackData.getId(), tiledLayer, raceTrackData.getMapArray(), int(BasicColorFactory.getInstance().RED))
        allbinaryTiledLayer.setCells(raceTrackData.getMapArray())
        return allbinaryTiledLayer
    

    # throws Exception
    @java_hints(raceTrackData="RaceTrackData")
    def getMiniInstance(self, raceTrackData):
        from ab.org.allbinary.game.layer.AllBinaryJ2METiledLayer import AllBinaryJ2METiledLayer
        from ab.javax.microedition.lcdui.game.TiledLayer import TiledLayer
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackData import RaceTrackData
        from ab.org.allbinary.media.graphics.geography.map.racetrack.TiledLayerFactory import TiledLayerFactory
        smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
        tiledLayer = TiledLayerFactory().getMiniInstance(raceTrackData)
        allbinaryTiledLayer = AllBinaryJ2METiledLayer(smallIntegerSingletonFactory.getAt((_jw if [_jw for _jw in (int(raceTrackData.getId()) + 100 + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)), tiledLayer, raceTrackData.getMapArray(), int(BasicColorFactory.getInstance().RED))
        allbinaryTiledLayer.setCells(raceTrackData.getMapArray())
        return allbinaryTiledLayer
# from javax.microedition.lcdui.game.TiledLayer import TiledLayer
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackData import RaceTrackData
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackInfo import RaceTrackInfo
# from org.allbinary.media.graphics.geography.map.racetrack.TiledLayerFactory import TiledLayerFactory


