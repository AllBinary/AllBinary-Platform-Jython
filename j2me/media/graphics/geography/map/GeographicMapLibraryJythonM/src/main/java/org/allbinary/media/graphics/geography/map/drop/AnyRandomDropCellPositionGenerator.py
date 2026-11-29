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
# package org.allbinary.media.graphics.geography.map.drop

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.media.graphics.geography.map.drop.BaseDropCellPositionGenerator import BaseDropCellPositionGenerator


@java_inherited_overloads
class AnyRandomDropCellPositionGenerator(BaseDropCellPositionGenerator):
    def _java_defaults(self):
        vars(self).setdefault("list_", None)
        vars(self).setdefault("geographicMapInterface", None)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.NullUtil import NullUtil
        self.list_ = BasicArrayListD()
        self.geographicMapInterface = NullUtil.getInstance().NULL_OBJECT

    def __init__(self):
        AnyRandomDropCellPositionGenerator._java_defaults(self)
        super(AnyRandomDropCellPositionGenerator, self).__init__()
        AnyRandomDropCellPositionGenerator._init_fields(self)
    

    # throws Exception
    def update(self, allBinaryGameLayerManager, geographicMapInterface):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        self.geographicMapInterface = geographicMapInterface
        basicGeographicMapCellPositionFactory = geographicMapInterface.getGeographicMapCellPositionFactory()
        randomFactory = MyRandomFactory.getInstance()
        tiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
        total = tiledLayer.getColumns() * tiledLayer.getRows()
        randomColumn = 0
        randomRow = 0
        geographicMapCellPosition = None
        index = total
        while True:
            index = index - 1
            if not (index >= 0): break
            randomColumn = randomFactory.getAbsoluteNextInt(tiledLayer.getColumns())
            randomRow = randomFactory.getAbsoluteNextInt(tiledLayer.getRows())
            geographicMapCellPosition = basicGeographicMapCellPositionFactory.getAt(randomColumn, randomRow)
            if self.isDropAllowedAt(geographicMapCellPosition):
                self.list_.add(geographicMapCellPosition)
    

    # throws Exception
    def processTick(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap


