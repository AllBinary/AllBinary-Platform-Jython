# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.game.behavior.topview

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.behavior.topview.TopViewCharacterBehavior import TopViewCharacterBehavior


@java_inherited_overloads
class NonPlayerTopViewCharacterBehavior(TopViewCharacterBehavior):
    def _java_defaults(self):
        vars(self).setdefault("geographicMapBehavior", None)
        vars(self).setdefault("CLIFF", None)

    def _init_fields(self):
        from ab.org.allbinary.media.graphics.geography.map.MultiGeographicMapBehavior import MultiGeographicMapBehavior
        from ab.org.allbinary.game.terrain.BasicTerrainInfo import BasicTerrainInfo
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        self.geographicMapBehavior = MultiGeographicMapBehavior()
        self.CLIFF = BasicTerrainInfo(AngleFactory.getInstance().DOWN)

    def __init__(self):
        NonPlayerTopViewCharacterBehavior._java_defaults(self)
        super(NonPlayerTopViewCharacterBehavior, self).__init__()
        NonPlayerTopViewCharacterBehavior._init_fields(self)
    

    # throws Exception
    @java_hints(layer="AllBinaryLayer", direction="Direction", x="int", y="int", geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", geographicMapCellPosition="GeographicMapCellPosition")
    def terrainEvent(self, layer, direction, x, y, geographicMapInterfaceArray, geographicMapCellTypeArray, geographicMapCellPosition):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        from ab.org.allbinary.game.terrain.TerrainEvent import TerrainEvent
        from ab.org.allbinary.game.terrain.TerrainEventCircularStaticPool import TerrainEventCircularStaticPool
        from ab.org.allbinary.game.terrain.TerrainEventHandler import TerrainEventHandler
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        maxColumns = geographicMapInterfaceArray[0].getAllBinaryTiledLayer().getColumns()
        if geographicMapCellPosition.getColumn() > 0 and geographicMapCellPosition.getColumn() < maxColumns:
            nextTerrainGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
            geographicMapCellPositionFactory = geographicMapInterfaceArray[0].getGeographicMapCellPositionFactory()
            if direction is DirectionFactory.getInstance().LEFT:
                nextTerrainGeographicMapCellPosition = geographicMapCellPositionFactory.getAt(geographicMapCellPosition.getColumn() - 1, geographicMapCellPosition.getRow())
            elif direction is DirectionFactory.getInstance().RIGHT:
                nextTerrainGeographicMapCellPosition = geographicMapCellPositionFactory.getAt(geographicMapCellPosition.getColumn() + 1, geographicMapCellPosition.getRow())
            self.geographicMapBehavior.getCellTypeAt(geographicMapInterfaceArray, geographicMapCellTypeArray, nextTerrainGeographicMapCellPosition)
            hasSolidBlock = self.hasSolidBlock(geographicMapInterfaceArray, geographicMapCellTypeArray)
            if not (hasSolidBlock):
                terrainEvent = TerrainEventCircularStaticPool.getInstance().getNext(self.CLIFF)
                TerrainEventHandler.getInstance(layer).fireEvent(terrainEvent)
    

    @java_hints(layer="AllBinaryLayer", geographicMapInterfaceArray="list[BasicGeographicMap]", x="int", y="int")
    def terrainMove(self, layer, geographicMapInterfaceArray, x, y):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        layer.moveDXY(x, y)
# from org.allbinary.media.graphics.geography.map.MultiGeographicMapBehavior import MultiGeographicMapBehavior
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.direction.DirectionFactory import DirectionFactory
# from org.allbinary.game.terrain.BasicTerrainInfo import BasicTerrainInfo
# from org.allbinary.game.terrain.TerrainEvent import TerrainEvent
# from org.allbinary.game.terrain.TerrainEventCircularStaticPool import TerrainEventCircularStaticPool
# from org.allbinary.game.terrain.TerrainEventHandler import TerrainEventHandler
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
# from org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory


