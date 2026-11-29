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

from ab.org.allbinary.media.graphics.geography.map.racetrack.AllBinaryTiledLayerFactoryInterface import AllBinaryTiledLayerFactoryInterface


class AllBinaryTiledLayerFactory(AllBinaryTiledLayerFactoryInterface):
    

    # throws Exception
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
    def getMiniInstance(self, raceTrackData):
        from ab.org.allbinary.game.layer.AllBinaryJ2METiledLayer import AllBinaryJ2METiledLayer
        from ab.javax.microedition.lcdui.game.TiledLayer import TiledLayer
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackData import RaceTrackData
        from ab.org.allbinary.media.graphics.geography.map.racetrack.TiledLayerFactory import TiledLayerFactory
        smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
        tiledLayer = TiledLayerFactory().getMiniInstance(raceTrackData)
        allbinaryTiledLayer = AllBinaryJ2METiledLayer(smallIntegerSingletonFactory.getAt(int(raceTrackData.getId()) + 100 + 1), tiledLayer, raceTrackData.getMapArray(), int(BasicColorFactory.getInstance().RED))
        allbinaryTiledLayer.setCells(raceTrackData.getMapArray())
        return allbinaryTiledLayer
# from javax.microedition.lcdui.game.TiledLayer import TiledLayer
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackData import RaceTrackData
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackInfo import RaceTrackInfo
# from org.allbinary.media.graphics.geography.map.racetrack.TiledLayerFactory import TiledLayerFactory


