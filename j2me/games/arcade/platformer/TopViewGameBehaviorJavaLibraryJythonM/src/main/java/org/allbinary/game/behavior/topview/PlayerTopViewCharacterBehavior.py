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
class PlayerTopViewCharacterBehavior(TopViewCharacterBehavior):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self):
        PlayerTopViewCharacterBehavior._java_defaults(self)
        super(PlayerTopViewCharacterBehavior, self).__init__()
        PlayerTopViewCharacterBehavior._init_fields(self)
    

    # throws Exception
    @java_hints(layer="AllBinaryLayer", direction="Direction", x="int", y="int", geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellPosition="GeographicMapCellPosition")
    def terrainEvent(self, layer, direction, x, y, geographicMapInterfaceArray, geographicMapCellPosition):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.game.tracking.TrackingEventCircularStaticPool import TrackingEventCircularStaticPool
        from ab.org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        TrackingEventHandler.getInstance().fireEvent(TrackingEventCircularStaticPool.getInstance().getNextInstance(layer))
    

    @java_hints(layer="AllBinaryLayer", geographicMapInterfaceArray="list[BasicGeographicMap]", x="int", y="int")
    def terrainMove(self, layer, geographicMapInterfaceArray, x, y):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapUtil import BasicGeographicMapUtil
        basicGeographicMapUtil = BasicGeographicMapUtil.getInstance()
        basicGeographicMapUtil.setPosition(geographicMapInterfaceArray, x, y)
    

    @java_hints(layer="AllBinaryLayer", ax="int", ay="int")
    def moveIfOnScreen(self, layer, ax, ay):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        pass
    

    @java_hints(terrainTiledLayer="AllBinaryTiledLayer", x="int", y="int")
    def isTiledLayerMoveable(self, terrainTiledLayer, x, y):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        return (terrainTiledLayer.getXP() + DisplayInfoSingleton.getInstance().getLastWidth() < terrainTiledLayer.getWidth() or x < 0) and (terrainTiledLayer.getXP() > 0 or x > 0)
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.game.tracking.TrackingEventCircularStaticPool import TrackingEventCircularStaticPool
# from org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.BasicGeographicMapUtil import BasicGeographicMapUtil
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition


